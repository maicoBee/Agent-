
import os, json
from pathlib import Path

def commit_stub(repo_path: str, message: str, files: list[str]) -> dict:
    # Platzhalter: schreibt ein log und gibt zurück, was committed würde
    log_path = Path(repo_path)/".agent_commit_preview.json"
    data = {"message": message, "files": files}
    log_path.write_text(json.dumps(data, indent=2), encoding="utf-8")
    return {"ok": True, "preview": str(log_path)}
