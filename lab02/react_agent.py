import os
import re
import sys
from pathlib import Path
from types import SimpleNamespace

from dotenv import load_dotenv
from litellm import completion

from tools import calculator, wiki_lookup


ROOT = Path(__file__).resolve().parent
load_dotenv(ROOT.parent / ".env")
MODEL = os.getenv("LLM_MODEL")

ACTION_RE = re.compile(
    r"Action:\s*(\w+)\s*\nAction Input:\s*(.*)",
    re.DOTALL,
)

SYSTEM_PROMPT = """You are a ReAct agent with exactly these tools:
- calculator: safely evaluate an arithmetic expression
- wiki_lookup: look up a Wikipedia page summary
- finish: return the final answer

On every step return exactly this format:
Thought: <your reasoning>
Action: calculator | wiki_lookup | finish
Action Input: <input for the tool, or the final answer if finish>

Use a tool only when needed. Stop with finish when the answer is ready.
Never invent an Observation. Do not include text after Action Input."""


def parse(text):
    match = ACTION_RE.search(text)
    if not match:
        return None, None
    return match.group(1).strip(), match.group(2).strip()


def run_agent(question, max_steps=6, trace_file=None, fake_replies=None):
    if not MODEL:
        raise RuntimeError("LLM_MODEL is not set. Add it to .env and try again.")

    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": question},
    ]
    trace = [f"Question: {question}"]

    for step in range(1, max_steps + 1):
        try:
            if fake_replies is not None:
                reply = fake_replies.pop(0)
                response = SimpleNamespace(
                    choices=[SimpleNamespace(message=SimpleNamespace(content=reply))]
                )
            else:
                call_args = {
                    "model": MODEL,
                    "messages": messages,
                    "temperature": 0,
                }
                if MODEL.startswith("groq/"):
                    call_args["stop"] = ["Observation:"]
                response = completion(**call_args)
        except Exception as exc:
            observation = f"Observation: Model call failed safely: {exc.__class__.__name__}"
            trace.append(observation)
            messages.append({"role": "user", "content": observation})
            continue
        reply = response.choices[0].message.content.strip()
        messages.append({"role": "assistant", "content": reply})
        trace.append(reply)

        action, action_input = parse(reply)
        if action is None:
            observation = (
                "Observation: Could not parse the reply. Return exactly the required "
                "Thought, Action, and Action Input format."
            )
            trace.append(observation)
            messages.append({"role": "user", "content": observation})
            continue

        action = action.lower()
        if action == "finish":
            trace.append(f"Finish: {action_input}")
            break

        if action == "calculator":
            result = calculator(action_input)
        elif action == "wiki_lookup":
            result = wiki_lookup(action_input)
        else:
            result = (
                f"Unknown action '{action}'. Choose calculator, wiki_lookup, or finish "
                "and use the required format."
            )

        observation = f"Observation: {result}"
        trace.append(observation)
        messages.append({"role": "user", "content": observation})
    else:
        trace.append(
            f"Stopped: max_steps ({max_steps}) reached without a finish action."
        )

    if trace_file:
        trace_file.parent.mkdir(parents=True, exist_ok=True)
        trace_file.write_text("\n\n".join(trace) + "\n", encoding="utf-8")

    return "\n".join(trace)


if __name__ == "__main__":
    if not MODEL:
        print("LLM_MODEL is not set. Add it to .env and try again.", file=sys.stderr)
        raise SystemExit(1)

    question = (
        "I have GHS 1,200. I want 4 bags of rice at GHS 185 each and "
        "3 gallons of oil at GHS 95 each. How much will I have left?"
    )
    print(run_agent(question, trace_file=ROOT / "evidence" / "trace_budget.txt"))
