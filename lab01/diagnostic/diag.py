import os
import sys
from pathlib import Path

from dotenv import load_dotenv
from litellm import completion


ROOT = Path(__file__).resolve().parents[2]
load_dotenv(ROOT / ".env")

MODEL = os.getenv("LLM_MODEL")
HERE = Path(__file__).resolve().parent


def main():
    if not MODEL:
        print("LLM_MODEL is not set. Add it to .env and try again.", file=sys.stderr)
        raise SystemExit(1)

    questions = [
        line.strip()
        for line in (HERE / "questions.txt").read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]

    total_tokens = 0
    output = ["# Diagnostic Answers", ""]

    for index, question in enumerate(questions, start=1):
        response = completion(
            model=MODEL,
            temperature=0,
            messages=[
                {"role": "system", "content": "Answer briefly and accurately."},
                {"role": "user", "content": question},
            ],
        )
        answer = response.choices[0].message.content.strip()
        total_tokens += getattr(response.usage, "total_tokens", 0) or 0
        output.extend([
            f"## Question {index}",
            "",
            question,
            "",
            "**Answer:**",
            "",
            answer,
            "",
        ])

    output.extend([
        "## Token usage",
        "",
        f"Total tokens used: {total_tokens}",
    ])
    (HERE / "answers.md").write_text("\n".join(output) + "\n", encoding="utf-8")
    print(f"Wrote {HERE / 'answers.md'}")
    print(f"Total tokens used: {total_tokens}")


if __name__ == "__main__":
    main()
