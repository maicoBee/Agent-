
from apscheduler.schedulers.blocking import BlockingScheduler
from .db import next_open_task, update_task
from .planner import plan
from .memory import append_note
from .tools import files, shell, github
from .config import cfg

class AgentRunner:
    def __init__(self):
        self.scheduler = BlockingScheduler()

        # alle 3 Minuten: ein Tick
        self.scheduler.add_job(self.tick_once, "interval", minutes=3, id="tick")

    def run_forever(self):
        self.scheduler.start()

    def tick_once(self):
        task = next_open_task()
        if not task:
            return
        update_task(task.id, status="doing")
        append_note(task.id, f"Starte Planung: {task.title}")
        p = plan(task.title)

        # minimaler Executor: nur Datei-/GitHub-/Shell-Demonstration
        steps = p.get("steps", [])
        for idx, st in enumerate(steps[:5], start=1):
            desc = st.get("desc", "")
            append_note(task.id, f"Step {idx}: {desc}")
            # heuristik: schreibe Ergebnis in /out/
            files.write_text(f"out/task_{task.id}_step_{idx}.txt", f"{desc}\n")

        # Commit-Vorschau
        prev = github.commit_stub("out", f"{cfg.AGENT_NAME}: Task {task.id}", 
                                  [f"out/task_{task.id}_step_{i+1}.txt" for i in range(len(steps[:5]))])
        append_note(task.id, f"Commit-Preview: {prev}")

        risks = p.get("risks", [])
        crits = p.get("acceptance_criteria", [])
        files.write_text(f"out/task_{task.id}_summary.json", __import__("json").dumps(
            {"plan": p, "risks": risks, "acceptance": crits}, indent=2))

        update_task(task.id, status="done")
