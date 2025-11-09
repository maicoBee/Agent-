
import subprocess, shlex
from ..config import cfg

def run(cmd: str) -> dict:
    if not cfg.ALLOW_SHELL:
        return {"ok": False, "error": "Shell ist deaktiviert (ALLOW_SHELL=false)."}
    try:
        out = subprocess.check_output(shlex.split(cmd), stderr=subprocess.STDOUT, timeout=60)
        return {"ok": True, "stdout": out.decode("utf-8", "ignore")}
    except subprocess.CalledProcessError as e:
        return {"ok": False, "error": e.output.decode("utf-8", "ignore")}
    except Exception as e:
        return {"ok": False, "error": str(e)}
