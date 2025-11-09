
import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
    OPENAI_MODEL   = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
    AGENT_NAME     = os.getenv("AGENT_NAME", "LocalAgent")
    DB_PATH        = os.getenv("DB_PATH", "agent.db")
    ALLOW_SHELL    = os.getenv("ALLOW_SHELL", "false").lower() == "true"
    ALLOW_HTTP     = os.getenv("ALLOW_HTTP", "false").lower() == "true"

cfg = Config()
