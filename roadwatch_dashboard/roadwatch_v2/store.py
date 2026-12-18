import sqlite3
from contextlib import closing
from datetime import datetime
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DB = ROOT / "data_v2" / "roadwatch_v2.sqlite3"
OUT = ROOT / "outputs_v2"
COLS = ["time", "kind", "model", "media", "prompt", "result", "seconds", "status"]

def _connect():
    DB.parent.mkdir(parents=True, exist_ok=True)
    c = sqlite3.connect(DB)
    c.execute(f"CREATE TABLE IF NOT EXISTS runs ({','.join(COLS)})")
    return c

def add(kind, model, media, prompt, result, seconds, ok=True):
    row = (datetime.now().isoformat(sep=" ", timespec="seconds"), kind, model,
           Path(media).name, prompt, result, seconds, "ok" if ok else "error")
    with closing(_connect()) as c, c:
        c.execute("INSERT INTO runs VALUES (?,?,?,?,?,?,?,?)", row)

def history():
    with closing(_connect()) as c:
        return pd.read_sql_query("SELECT * FROM runs ORDER BY rowid DESC", c)

def export_csv():
    OUT.mkdir(exist_ok=True)
    path = OUT / f"history_{datetime.now():%Y%m%d_%H%M%S}.csv"
    history().to_csv(path, index=False, encoding="utf-8-sig")
    return str(path)
