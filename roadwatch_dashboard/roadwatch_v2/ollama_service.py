import time
import ollama

HOST = "http://localhost:11434"
client = ollama.Client(host=HOST, timeout=600)

def discover():
    """Return (vision_choices, table_rows, status). Choices are (label, name)."""
    try:
        models = client.list().models
    except Exception as e:
        return [], [], f"🔴 Ollama unreachable at {HOST}: {e}"
    choices, rows = [], []
    for item in models:
        name = item.model
        try:
            caps = client.show(name).capabilities
        except Exception:
            caps = None
        if not caps:
            support = "unverified"
            choices.append((f"{name} (vision unverified)", name))
        elif "vision" in caps:
            support = "yes"
            choices.append((name, name))
        else:
            support = "no"
        rows.append([name, support, round((item.size or 0) / 1e9, 2)])
    note = "" if choices else " No vision model found: pull one, then refresh."
    return choices, rows, f"🟢 Connected. {len(rows)} installed, {len(choices)} selectable.{note}"

def analyse(model, image, prompt):
    """Return (ok, answer_or_error, seconds)."""
    start = time.perf_counter()
    try:
        r = client.chat(model=model, options={"temperature": 0, "num_predict": 1024},
                        messages=[{"role": "user", "content": prompt, "images": [str(image)]}])
        text = (r.message.content or "").strip()
        ok = bool(text)
        text = text or "The model returned an empty response."
    except Exception as e:
        ok, text = False, f"{model} failed: {e}"
    return ok, text, round(time.perf_counter() - start, 2)
