import os
import sys
from dotenv import load_dotenv
from litellm import completion
 
load_dotenv()
MODEL = os.getenv("LLM_MODEL")
if not MODEL:
    print("LLM_MODEL is not set. Add it to .env and try again.", file=sys.stderr)
    raise SystemExit(1)


def call_model(temperature):
    resp = completion(
        model=MODEL,
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": "In one sentence, what is an intelligent agent?"},
        ],
        temperature=temperature,
    )
    return resp.choices[0].message.content, resp.usage


for temperature in (0, 1):
    print(f"\nTemperature {temperature}")
    for run in range(1, 4):
        answer, usage = call_model(temperature)
        print(f"Answer {run}: {answer}")
        print(f"Usage: prompt_tokens={usage.prompt_tokens}, completion_tokens={usage.completion_tokens}")