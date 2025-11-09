
from sqlalchemy import create_engine, Column, Integer, String, DateTime, Text
from sqlalchemy.orm import declarative_base, sessionmaker
from .config import cfg
from datetime import datetime

Base = declarative_base()
engine = create_engine(f"sqlite:///{cfg.DB_PATH}")
Session = sessionmaker(bind=engine)

class Task(Base):
    __tablename__ = "tasks"
    id = Column(Integer, primary_key=True)
    title = Column(String(400))
    status = Column(String(40), default="open")   # open, doing, done, failed
    due_at = Column(DateTime, nullable=True)
    notes = Column(Text, default="")

def init_db():
    Base.metadata.create_all(engine)

def add_task(title: str, due_at: str | None):
    dt = None
    if due_at:
        dt = datetime.fromisoformat(due_at)
    with Session() as s:
        t = Task(title=title, due_at=dt)
        s.add(t)
        s.commit()

def list_tasks():
    with Session() as s:
        return s.query(Task).order_by(Task.id.desc()).all()

def next_open_task():
    with Session() as s:
        return s.query(Task).filter(Task.status=="open").order_by(Task.id.asc()).first()

def update_task(task_id: int, **kwargs):
    with Session() as s:
        t = s.get(Task, task_id)
        if not t:
            return
        for k, v in kwargs.items():
            setattr(t, k, v)
        s.commit()
