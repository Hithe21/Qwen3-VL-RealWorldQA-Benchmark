import gradio as gr
import pandas as pd
from . import media, store, views
from .ollama_service import HOST, analyse, discover

PROMPT = """Inspect this road image using only visible evidence.
Anomaly: Yes or No
Type: accident, blockage, flooding, road damage, fire, debris, animal, other or none
Severity: low, medium, high or none
Description: two or three sentences."""

PAGES = ["Overview", "Image inspection", "VLM comparison", "Video analysis",
         "YOLO detection", "Analytics and history"]

def need(value, message):
    if not value:
        raise gr.Error(message)

def overview(models=None):
    df = store.history()
    recent = df[["time", "kind", "model", "media", "status"]].head(8)
    return views.kpis(df, models), recent

def analytics():
    df = store.history()
    ok = df[(df.status == "ok") & (df.kind != "yolo")]
    speed = ok.groupby("model").seconds.mean().round(2).sort_values()
    kinds = df.kind.value_counts()
    table_df = df[["time", "kind", "model", "media", "seconds", "status", "result"]]
    note = "" if len(df) else views.empty("No inspections recorded yet.")
    return (views.bars("Average inference time by model (seconds)", list(speed.items()), " s"),
            views.bars("Inspections by type (count)", list(kinds.items())),
            note, gr.update(value=table_df, visible=bool(len(df))))

def refresh():
    choices, rows, message = discover()
    first = choices[0][1] if choices else None
    # A separate update per output: Gradio consumes the dict while processing it.
    return (views.status(message), rows,
            gr.update(choices=choices, value=first),
            gr.update(choices=choices, value=first),
            gr.update(choices=choices, value=[]), len(choices))

def inspect(image, model, prompt):
    need(image, "Upload an image.")
    need(model, "Select a model.")
    ok, text, secs = analyse(model, image, prompt)
    store.add("image", model, image, prompt, text, secs, ok)
    return views.result(ok, text, secs)

def compare(image, models, prompt):
    need(image, "Upload an image.")
    need(models, "Select at least one model.")
    done = []
    yield views.comparison(models, done)
    for m in models:
        ok, text, secs = analyse(m, image, prompt)
        store.add("compare", m, image, prompt, text, secs, ok)
        done.append((ok, text, secs))
        yield views.comparison(models, done)

def extract(video, count):
    need(video, "Upload a video.")
    frames = media.extract_frames(video, count)
    need(frames, "No frames could be read from this video.")
    labels = [(t, p) for p, t in frames]
    shown = [(p, f"Frame {i} at {t}") for i, (p, t) in enumerate(frames, 1)]
    return shown, gr.update(choices=labels, value=[frames[0][0]]), dict(frames)

def analyse_frames(frames, model, prompt, times):
    need(frames, "Extract and select frames first.")
    need(model, "Select a model.")
    rows = []
    for f in frames:
        ok, text, secs = analyse(model, f, prompt)
        store.add("video", model, f, prompt, text, secs, ok)
        rows.append([times.get(f, "–"), secs, text])
        yield rows

def yolo(image, weights, conf):
    need(image, "Upload an image.")
    try:
        path, rows, secs = media.detect(image, weights, conf)
    except Exception as e:
        raise gr.Error(f"YOLO failed: {e}")
    store.add("yolo", weights, image, "", str(rows), secs)
    shown = [[c, f"{v:.1%}", box] for c, v, box in sorted(rows, key=lambda r: -r[1])]
    note = f"**{len(rows)} objects** detected in {secs} s" if rows else "No objects above this threshold."
    return path, shown, note

def table(headers):
    return gr.Dataframe(headers=headers, wrap=True, interactive=False)

def prompt_box():
    return gr.Textbox(PROMPT, label="Prompt", lines=5)

def build():
    with gr.Blocks(title="RoadWatch V2") as demo:
        with gr.Sidebar():
            gr.Markdown("# RoadWatch\nRoad anomaly intelligence")
            nav = [gr.Button(p, variant="primary" if i == 0 else "secondary", elem_id=f"nav{i}")
                   for i, p in enumerate(PAGES)]
            refresh_btn = gr.Button("Refresh models")

        with gr.Column() as p0:
            gr.Markdown(f"# Overview\nOllama endpoint: `{HOST}`")
            status = gr.HTML(views.status("Checking Ollama…").replace(" bad", " info"))
            summary = gr.HTML()
            n_models = gr.State(None)
            gr.Markdown("### Installed models")
            models_table = gr.Dataframe(headers=["Model", "Vision", "Size (GB)"], interactive=False)
            gr.Markdown("### Recent activity")
            recent = gr.Dataframe(interactive=False)

        with gr.Column(visible=False) as p1:
            gr.Markdown("# Image inspection")
            with gr.Row():
                with gr.Column():
                    img = gr.Image(type="filepath", label="Road image")
                    model = gr.Dropdown([], label="Vision model")
                    prompt = prompt_box()
                    run = gr.Button("Analyse image", variant="primary")
                with gr.Column():
                    answer = gr.HTML(views.empty("Upload an image and select Analyse image."),
                                     min_height=200)
            run.click(inspect, [img, model, prompt], answer)

        with gr.Column(visible=False) as p2:
            gr.Markdown("# VLM comparison")
            cimg = gr.Image(type="filepath", label="Road image", height=300)
            cmodels = gr.CheckboxGroup([], label="Models (run one after another)")
            cprompt = prompt_box()
            crun = gr.Button("Compare models", variant="primary")
            cout = gr.HTML(views.empty("Choose models to compare their responses side by side."))
            crun.click(compare, [cimg, cmodels, cprompt], cout)

        with gr.Column(visible=False) as p3:
            gr.Markdown("# Video analysis")
            video = gr.Video(label="Road video")
            count = gr.Slider(1, 24, 8, step=1, label="Frames to extract")
            ext = gr.Button("Extract frames")
            gallery = gr.Gallery(columns=4, height="auto", object_fit="contain", label="Extracted frames")
            picks = gr.CheckboxGroup([], label="Frames to analyse (by timestamp)")
            vmodel = gr.Dropdown([], label="Vision model")
            vprompt = prompt_box()
            vrun = gr.Button("Analyse selected frames", variant="primary")
            vout = table(["Timestamp", "Seconds", "Response"])
            times = gr.State({})
            ext.click(extract, [video, count], [gallery, picks, times])
            vrun.click(analyse_frames, [picks, vmodel, vprompt, times], vout)

        with gr.Column(visible=False) as p4:
            gr.Markdown("# YOLO detection")
            with gr.Row():
                yimg = gr.Image(type="filepath", label="Road image", height=420)
                yout = gr.Image(label="Annotated detections", height=420)
            weights = gr.Dropdown(["yolo26n.pt", "yolo11n.pt"], value="yolo26n.pt",
                                  allow_custom_value=True, label="Weights file")
            conf = gr.Slider(0.05, 0.95, 0.25, label="Confidence threshold")
            yrun = gr.Button("Detect objects", variant="primary")
            ytime = gr.Markdown()
            yrows = table(["Class", "Confidence", "Box (x1, y1, x2, y2)"])
            yrun.click(yolo, [yimg, weights, conf], [yout, yrows, ytime])

        with gr.Column(visible=False) as p5:
            gr.Markdown("# Analytics and history")
            with gr.Row():
                speed = gr.HTML()
                counts = gr.HTML()
            note = gr.HTML()
            hist = gr.Dataframe(wrap=True, interactive=False,
                                column_widths=["14%", "8%", "18%", "10%", "8%", "7%", "35%"])
            export = gr.Button("Export CSV")
            csv = gr.File(label="CSV file")
            export.click(store.export_csv, None, csv)

        pages = [p0, p1, p2, p3, p4, p5]
        def show(i):
            return ([gr.update(visible=j == i) for j in range(6)] +
                    [gr.update(variant="primary" if j == i else "secondary") for j in range(6)])
        for i, button in enumerate(nav):
            event = button.click(lambda i=i: show(i), None, pages + nav)
            if i == 0:
                event.then(overview, n_models, [summary, recent])
            if i == 5:
                event.then(analytics, None, [speed, counts, note, hist])

        outputs = [status, models_table, model, vmodel, cmodels, n_models]
        for trigger in (refresh_btn.click, demo.load):
            trigger(refresh, None, outputs).then(overview, n_models, [summary, recent])
    return demo

def launch():
    build().queue(default_concurrency_limit=1).launch(
        server_name="127.0.0.1", server_port=7860, share=False, css=views.CSS, footer_links=[],
        theme=gr.themes.Base(primary_hue="cyan", neutral_hue="slate"),
        allowed_paths=[str(store.OUT)])
