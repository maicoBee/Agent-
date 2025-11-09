
# simple tag-based memory (persists in DB notes)
from .db import Session, Task
from datetime import datetime

def append_note(task_id: int, text: str):
    with Session() as s:
        t = s.get(Task, task_id)
        if not t:
            return
        stamp = datetime.utcnow().isoformat(timespec="seconds")
        t.notes = (t.notes or "") + f"\n[{stamp}] {text}"
        s.commit()
