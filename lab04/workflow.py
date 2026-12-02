import json
import os
import re
from pathlib import Path
from typing import Callable, TypedDict
from dotenv import load_dotenv
from litellm import completion
from langgraph.graph import StateGraph, START, END
 
load_dotenv()
MODEL = os.getenv("LLM_MODEL")
 
class State(TypedDict, total=False):
    complaint: str
    category: str
    sentiment: str
    team: str
    next_steps: str
    reply: str
    verdict: str
    revision_reason: str
    revisions: int
    check_reason: str
 
def llm(system: str, user: str) -> str:
    messages = [
        {"role": "system", "content": system},
        {"role": "user", "content": user},
    ]
    try:
        r = completion(model=MODEL, temperature=0, messages=messages)
    except Exception as exc:
        is_rate_limit = "429" in str(exc) or "rate_limit" in str(exc).lower()
        backup = os.getenv("GEMINI_API_KEY")
        if not is_rate_limit or not backup:
            raise
        backup_model = os.getenv("LLM_MODEL_BACKUP", "gemini/gemini-3.5-flash-lite")
        r = completion(model=backup_model, messages=messages)
    return r.choices[0].message.content.strip()


LAB_DIR = Path(__file__).resolve().parent
SKILL_DIR = LAB_DIR / "skills" / "complaint-reply"
USE_SKILL = os.getenv("USE_SKILL", "true").lower() == "true"


def classify(state: State) -> dict:
    complaint = state["complaint"]
    system = (
        "Classify the complaint into exactly one category: billing, network, account, or other. "
        "billing means charges, refunds or plan prices; network means outages, speed or connectivity; "
        "account means profile, address, phone number or transfer; other means none of the above. "
        "Reply with one lowercase word only."
    )
    category = llm(system, complaint).strip().lower()
    category = re.sub(r"[^a-z]", "", category)
    if not category:
        category = "other"
    return {"category": category if category in {"billing", "network", "account", "other"} else "other"}


def sentiment(state: State) -> dict:
    complaint = state["complaint"]
    system = (
        "Classify the customer's emotional tone as exactly one of: positive, neutral, negative, angry. "
        "Reply with one lowercase word only."
    )
    value = llm(system, complaint).strip().lower()
    value = re.sub(r"[^a-z]", "", value)
    return {"sentiment": value if value in {"positive", "neutral", "negative", "angry"} else "negative"}


def billing(state: State) -> dict:
    return {"team": "billing", "next_steps": "Review the charge, confirm the applicable plan price, and reply with a clear billing action."}


def network(state: State) -> dict:
    return {"team": "network", "next_steps": "Check the reported area and outage window, and provide an investigation or restoration timeframe."}


def account(state: State) -> dict:
    return {"team": "account", "next_steps": "Verify the account safely and explain the steps for address or phone-number changes."}


def other(state: State) -> dict:
    return {"team": "other", "next_steps": "Route the complaint to the relevant NetLink Ghana team and provide a response timeframe."}


def load_skill_files() -> tuple[str, str, str]:
    skill = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
    policy = (SKILL_DIR / "references" / "policy.md").read_text(encoding="utf-8")
    example = (SKILL_DIR / "examples" / "good_reply.md").read_text(encoding="utf-8")
    return skill, policy, example


def draft(state: State) -> dict:
    baseline = (
        "Draft a polite, plain-English reply to the customer complaint. "
        "Include a NetLink Ghana ticket number, an apology, and a specific next step."
    )
    if USE_SKILL:
        skill, policy, example = load_skill_files()
        system = f"{skill}\n\nPOLICY:\n{policy}\n\nGOOD EXAMPLE:\n{example}"
    else:
        system = baseline

    context = (
        f"Category: {state['category']}\n"
        f"Sentiment: {state['sentiment']}\n"
        f"Team: {state['team']}\n"
        f"Next steps: {state['next_steps']}\n"
        f"Revision instructions: {state.get('revision_reason', 'None')}\n"
        f"Complaint: {state['complaint']}"
    )
    reply = llm(system, context)
    return {"reply": reply}


def check(state: State) -> dict:
    reply = state["reply"]
    system = (
        "Check whether the reply includes: (1) an apology, (2) a ticket number matching "
        "NL-YYYY-NNNN, and (3) a next step with a timeframe. "
        "Return strict JSON only: {\"verdict\":\"PASS\"|\"FAIL\",\"reason\":\"short reason\"}"
    )
    raw = llm(system, reply)
    match = re.search(r"\{.*\}", raw, re.DOTALL)
    try:
        result = json.loads(match.group(0)) if match else {}
        verdict = "PASS" if str(result.get("verdict", "")).upper() == "PASS" else "FAIL"
        reason = str(result.get("reason", "The reply did not meet all required elements.")).strip()
    except json.JSONDecodeError:
        verdict = "FAIL"
        reason = "The evaluator returned invalid JSON."
    return {"verdict": verdict, "check_reason": reason}


def revise(state: State) -> dict:
    system = (
        "Revise the customer reply to fix every missing requirement. "
        "Keep it polite and plain, include an apology, one NL-YYYY-NNNN ticket number, "
        "and a next step with a clear timeframe."
    )
    revised = llm(
        system,
        f"Current reply:\n{state['reply']}\n\nFailures to fix:\n{state.get('check_reason', 'Missing required elements.')}",
    )
    return {"reply": revised, "revision_reason": state.get("check_reason", ""), "revisions": state.get("revisions", 0) + 1}


def route_to_team(state: State) -> str:
    return state["category"]


def should_revise(state: State) -> str:
    if state.get("verdict") == "FAIL" and state.get("revisions", 0) < 1:
        return "revise"
    return "end"


def build_app():
    g = StateGraph(State)
    nodes: list[tuple[str, Callable]] = [
        ("classify", classify),
        ("sentiment", sentiment),
        ("join", lambda state: {}),
        ("billing", billing),
        ("network", network),
        ("account", account),
        ("other", other),
        ("draft", draft),
        ("check", check),
        ("revise", revise),
    ]
    for name, fn in nodes:
        g.add_node(name, fn)

    g.add_edge(START, "classify")
    g.add_edge(START, "sentiment")
    g.add_edge(["classify", "sentiment"], "join")
    g.add_conditional_edges("join", route_to_team, {
        "billing": "billing",
        "network": "network",
        "account": "account",
        "other": "other",
    })
    for team in ("billing", "network", "account", "other"):
        g.add_edge(team, "draft")
    g.add_edge("draft", "check")
    g.add_conditional_edges("check", should_revise, {"revise": "revise", "end": END})
    g.add_edge("revise", "check")
    return g.compile()


def run_complaint(complaint: str) -> dict:
    app = build_app()
    return app.invoke({
        "complaint": complaint,
        "revisions": 0,
    })


if __name__ == "__main__":
    if not MODEL:
        raise SystemExit("LLM_MODEL is not set. Add it to .env.")
    samples = [
        "I was charged GHS 350 instead of GHS 250 and need an explanation.",
        "My internet has been disconnected in Madina for three evenings.",
        "I moved to East Legon and want to transfer my service.",
    ]
    for complaint in samples:
        result = run_complaint(complaint)
        print(json.dumps(result, ensure_ascii=False, indent=2))
