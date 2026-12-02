import os
import sys

from dotenv import load_dotenv
from litellm import completion

load_dotenv()
MODEL = os.getenv("LLM_MODEL")
HERE = os.path.dirname(os.path.abspath(__file__))


def load_facts():
    with open(os.path.join(HERE, "facts.md"), encoding="utf-8") as f:
        return f.read()


SYSTEM_PROMPT = """You are the Campus Info Bot for a fictional university department.

Rules:
- Answer only from the Facts section below.
- Be concise, helpful and accurate.
- If a requested fact is not in the Facts section, say that you do not have that
  information and point the user to the Undergraduate Office.
- If the user's wording refers to something mentioned earlier, use the conversation
  history and preserve the same subject.
- Never ask for passwords, PINs, NHIS numbers or other personal details.
- Do not invent office locations, times, staff names or policies.

Limits:
- You can only reply with text.
- You cannot register students, change records, make bookings, send email or use
  tools.

Facts:
{facts}
"""


def main():
    if not MODEL:
        print("LLM_MODEL is not set. Add it to .env and try again.", file=sys.stderr)
        raise SystemExit(1)

    system = SYSTEM_PROMPT.format(facts=load_facts())
    history = []  # the percept sequence: every message so far
    print("Campus Info Bot. Type 'quit' to exit.")
    while True:
        try:
            user_text = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if user_text.lower() == "quit":
            break
        history.append({"role": "user", "content": user_text})
        resp = completion(
            model=MODEL,
            messages=[{"role": "system", "content": system}] + history,
            temperature=0,
        )
        reply = resp.choices[0].message.content
        history.append({"role": "assistant", "content": reply})
        print("Bot:", reply)


if __name__ == "__main__":
    main()