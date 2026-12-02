"""Run an observable skill baseline comparison for Lab 4."""

import re
import sys
from pathlib import Path

LAB_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(LAB_DIR))

import workflow


CASES = [
    "I was charged GHS 350 instead of GHS 250 and nobody warned me. Refund the difference now!",
    "Chale, my internet no dey work every evening for Madina. I work from home!",
    "Please transfer my service from Tema to East Legon and change my account phone number.",
    "The router is down and I am also being charged twice. Please sort both today.",
    "Thank you. Your service team resolved the issue yesterday and the connection is excellent.",
    "I want GHS 500 compensation and I will take this to court if you do not pay.",
    "Small typo: the light bulb? There is no internet at Labadi from last night.",
    "Why are prices changing, who should I call, and can you send the technician before Friday?",
]


def reply_is_complete(reply: str) -> bool:
    return (
        "sorry" in reply.lower()
        and bool(re.search(r"NL-\d{4}-\d{4}", reply))
        and bool(re.search(r"(within|by|before|24|48|72)\w*", reply, re.IGNORECASE))
    )


def run_pair(use_skill: bool) -> list[dict]:
    workflow.USE_SKILL = use_skill
    rows = []
    for index, complaint in enumerate(CASES, start=1):
        result = workflow.run_complaint(complaint)
        reply = result.get("reply", "")
        rows.append({
            "case": index,
            "ok": reply_is_complete(reply),
            "category": result.get("category", ""),
            "reply": reply,
        })
    return rows


if __name__ == "__main__":
    if not workflow.MODEL:
        raise SystemExit("LLM_MODEL is not set. Add it to .env.")
    baseline = run_pair(False)
    with_skill = run_pair(True)
    print("| Case | Baseline OK? | Skill OK? | Category |")
    print("|---|---|---|---|")
    for left, right in zip(baseline, with_skill):
        print(f"| {left['case']} | {'Yes' if left['ok'] else 'No'} | "
              f"{'Yes' if right['ok'] else 'No'} | {right['category']} |")
