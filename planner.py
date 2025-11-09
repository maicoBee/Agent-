
from openai import OpenAI
from .config import cfg

SYSTEM = (
    "Du bist ein präziser Planer-Agent. "
    "Zerlege das Ziel in maximal 5 konkrete, testbare Schritte. "
    "Gib JSON mit fields: steps=[{desc,tool_hint?}], risks, acceptance_criteria."
)

def plan(goal: str) -> dict:
    client = OpenAI(api_key=cfg.OPENAI_API_KEY)
    resp = client.chat.completions.create(
        model=cfg.OPENAI_MODEL,
        messages=[
            {"role":"system","content": SYSTEM},
            {"role":"user","content": f"Ziel: {goal}"}
        ],
        temperature=0.2
    )
    text = resp.choices[0].message.content
    # naive JSON fallback
    import json, re
    try:
        return json.loads(text)
    except Exception:
        m = re.search(r"\{[\s\S]*\}\s*$", text)
        if m:
            try:
                return json.loads(m.group(0))
            except Exception:
                pass
        return {"steps":[{"desc":"Unklare Planungsausgabe, manuelle Prüfung nötig."}],
                "risks":["LLM-Ausgabe nicht als JSON."],
                "acceptance_criteria":["Plan von Hand prüfen."]}
