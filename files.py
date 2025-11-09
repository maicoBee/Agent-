
from pathlib import Path

def write_text(path: str, content: str):
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding="utf-8")
    return str(p)

def read_text(path: str):
    p = Path(path)
    return p.read_text(encoding="utf-8")
