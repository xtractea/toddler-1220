import os
from pathlib import Path

CONCESSION = "I'll eat one pea and sleep"
DEMANDS = ["three stories", "no blanket", "sing the dinosaur song twice"]

def negotiate(concession, demands):
    ask = ", ".join(demands[:-1]) + f", and {demands[-1]}"
    text = f"{concession}, but first {ask} — final offer."
    assert len(text) <= 120, len(text)
    return text

def emit(text):
    out = Path("/output") if Path("/output").is_dir() else Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)

if __name__ == "__main__":
    emit(negotiate(CONCESSION, DEMANDS))
