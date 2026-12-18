"""Presentation only: CSS and HTML renderers. All dynamic text is escaped."""
import re
from html import escape
from urllib.parse import quote

ICONS = ["M3 3h7v7H3zM14 3h7v7h-7zM3 14h7v7H3zM14 14h7v7h-7z",
         "M3 5h18v14H3zM3 16l5-5 4 4 3-3 6 6", "M4 4h6v16H4zM14 4h6v16h-6z",
         "M3 6h12v12H3zM15 10l6-3v10l-6-3", "M4 8V4h4M16 4h4v4M20 16v4h-4M8 20H4v-4M9 9h6v6H9z",
         "M4 20V10M10 20V4M16 20v-7M2 20h20"]

def _icon(i, d):
    svg = ("<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' "
           f"stroke='black' stroke-width='1.8'><path d='{d}'/></svg>")
    return (f"#nav{i}::before{{content:'';width:18px;height:18px;margin-right:12px;flex:none;"
            f"background:currentColor;mask:url(\"data:image/svg+xml,{quote(svg)}\") center/contain no-repeat}}")

CSS = """
:root, .dark {
 --body-background-fill:#0a101c; --body-text-color:#e8eef8; --body-text-color-subdued:#94a3b8;
 --background-fill-primary:#121a29; --background-fill-secondary:#0e1523;
 --block-background-fill:#121a29; --block-border-color:#243147; --border-color-primary:#243147;
 --block-label-background-fill:#121a29; --block-label-text-color:#8bdcf5;
 --block-title-text-color:#cbd5e1; --input-background-fill:#0c1320; --block-radius:10px;
 --button-primary-background-fill:#38c6e6; --button-primary-text-color:#06101c;
 --button-primary-background-fill-hover:#6ad6ef;
 --button-secondary-background-fill:#1a2538; --button-secondary-text-color:#e8eef8;
 --table-even-background-fill:#121a29; --table-odd-background-fill:#0e1523;
 --color-accent:#38c6e6;
}
.gradio-container h1 {font-size:1.55rem; font-weight:600}
.sidebar {background:#0d1422; border-right:1px solid #243147}
.sidebar button {justify-content:flex-start; border:1px solid transparent}
.sidebar button.secondary {background:transparent}
.sidebar button.secondary:hover {background:#1a2538; border-color:#243147}
button:focus-visible {outline:2px solid #6ad6ef; outline-offset:2px}
.grid {display:grid; gap:14px; grid-template-columns:repeat(auto-fit,minmax(min(100%,230px),1fr))}
.compare {grid-template-columns:repeat(auto-fit,minmax(min(100%,340px),1fr))}
.card {background:#121a29; border:1px solid #243147; border-radius:10px; padding:18px; min-width:0}
.muted {color:#94a3b8; font-size:.85rem}
.big {font-size:2rem; font-weight:600; font-variant-numeric:tabular-nums; margin-top:6px}
.pill {display:inline-block; padding:3px 12px; border-radius:99px; border:1px solid currentColor; font-size:.82rem}
.good {color:#5eead4} .warn {color:#fbbf24} .bad {color:#fb7185} .info {color:#6ad6ef}
.text {white-space:pre-wrap; overflow-wrap:anywhere; line-height:1.65; margin-top:12px; max-height:420px; overflow:auto}
.row {display:flex; justify-content:space-between; gap:10px; flex-wrap:wrap; align-items:center}
.bar {height:8px; border-radius:4px; background:#38c6e6; margin:6px 0 14px}
.empty {text-align:center; color:#94a3b8; padding:34px; border-style:dashed}
""" + "".join(_icon(i, d) for i, d in enumerate(ICONS))

def empty(message):
    return f"<div class='card empty'>{escape(message)}</div>"

def status(message):
    tone = "good" if "Connected" in message else "bad"
    return f"<span class='pill {tone}'>{escape(message.lstrip('🟢🔴 '))}</span>"

def kpis(df, models):
    ok = df[df.status == "ok"]
    vlm = ok[ok.kind != "yolo"]
    cards = [("Total inspections", len(df)), ("Successful inspections", len(ok)),
             ("Vision models available", "–" if models is None else models),
             ("Average VLM inference time", f"{vlm.seconds.mean():.1f} s" if len(vlm) else "–")]
    return "<div class='grid'>" + "".join(
        f"<div class='card'><div class='muted'>{a}</div><div class='big'>{b}</div></div>"
        for a, b in cards) + "</div>"

def _field(text, name):
    m = re.search(rf"(?im)^[\s*#-]*{name}[\s*]*:[\s*]*(.+?)[\s*.]*$", text)
    return m.group(1) if m else "Not stated"

def result(ok, text, seconds):
    anomaly, severity = _field(text, "Anomaly"), _field(text, "Severity")
    flag = {"yes": "bad", "no": "good"}.get(anomaly.lower(), "info")
    level = {"high": "bad", "medium": "warn", "low": "good"}.get(severity.lower(), "info")
    head = ""
    if ok:
        head = "<div class='grid'>" + "".join(
            f"<div class='card'><div class='muted'>{a}</div><div class='big {c}' "
            f"style='font-size:1.3rem'>{escape(b.capitalize())}</div></div>"
            for a, b, c in [("Anomaly", anomaly, flag), ("Event type", _field(text, "Type"), "info"),
                            ("Severity", severity, level)]) + "</div>"
    label = "Full model response" if ok else "Analysis failed"
    return (f"{head}<div class='card' style='margin-top:14px'><div class='row'><b>{label}</b>"
            f"<span class='muted'>Inference time {seconds} s</span></div>"
            f"<div class='text'>{escape(text)}</div></div>")

def comparison(models, done):
    """done: list of (ok, text, seconds) for the first len(done) models."""
    cards = []
    for i, name in enumerate(models):
        if i < len(done):
            ok, text, secs = done[i]
            state, tone, timing = ("Completed", "good", f"{secs} s") if ok else ("Failed", "bad", f"{secs} s")
        else:
            state, tone = ("Running", "info") if i == len(done) else ("Waiting", "muted")
            text, timing = "", "–"
        cards.append(f"<div class='card'><b style='overflow-wrap:anywhere'>{escape(name)}</b>"
                     f"<div class='row' style='margin-top:10px'><span class='pill {tone}'>{state}</span>"
                     f"<span class='muted'>{timing}</span></div><div class='text'>{escape(text)}</div></div>")
    return "<div class='grid compare'>" + "".join(cards) + "</div>"

def bars(title, pairs, unit=""):
    if not pairs:
        return empty(f"{title}: no data yet. Run an inspection to see this chart.")
    top = max(v for _, v in pairs) or 1
    rows = "".join(
        f"<div class='row'><span style='overflow-wrap:anywhere'>{escape(str(k))}</span>"
        f"<b>{v:g}{unit}</b></div><div class='bar' style='width:{max(v / top * 100, 2):.0f}%'></div>"
        for k, v in pairs)
    return f"<div class='card'><div class='muted' style='margin-bottom:14px'>{title}</div>{rows}</div>"
