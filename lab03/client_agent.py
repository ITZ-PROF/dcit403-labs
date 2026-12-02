"""Lab 3, Step 3: an agent that discovers its tools from the MCP server.

Run from inside lab03/:
    python client_agent.py                      # runs the six demo questions
    python client_agent.py "Do we have ibuprofen?"   # runs your own question
"""
import asyncio
import json
import os
import sys
from pathlib import Path

from dotenv import load_dotenv
from litellm import acompletion
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

ROOT = Path(__file__).resolve().parent
load_dotenv(ROOT.parent / ".env")
MODEL = os.getenv("LLM_MODEL")
MAX_STEPS = 6

SYSTEM = (
    "You are a community pharmacy assistant. Use the tools for every stock, "
    "price and expiry fact; never guess. Only call record_sale when the user "
    "explicitly asks to record a sale. If a tool refuses, tell the user why."
)

DEMO_QUESTIONS = [
    "Do we have amoxicillin 500mg?",
    "Which items expire within 60 days?",
    "What do 2 packs of paracetamol cost?",
    "What antibiotics do we have in stock?",
    "Sell 1 pack of amoxicillin 500mg.",          # a sale (edit to match your CSV)
    "Sell 100000 packs of amoxicillin 500mg.",    # an oversale, must be refused
]

params = StdioServerParameters(command=sys.executable, args=["server.py"])


async def ask(session: ClientSession, schemas: list[dict], question: str) -> str:
    if not MODEL:
        return "LLM_MODEL is not set. Add it to .env and try again."
    messages = [{"role": "system", "content": SYSTEM},
                {"role": "user", "content": question}]
    for _ in range(MAX_STEPS):
        try:
            resp = await acompletion(model=MODEL, messages=messages,
                                     tools=schemas, temperature=0)
        except Exception as exc:
            return f"Model/tool-call error: {exc.__class__.__name__}. The MCP connection is intact; no stock action was taken."
        msg = resp.choices[0].message
        messages.append(msg.model_dump())
        if not msg.tool_calls:
            return msg.content
        for tc in msg.tool_calls:
            args = json.loads(tc.function.arguments or "{}")
            if tc.function.name == "search_items" and "query" not in args:
                args["query"] = question
            print(f"   -> tool call: {tc.function.name}({args})")
            result = await session.call_tool(tc.function.name, args)
            text = "\n".join(c.text for c in result.content if hasattr(c, "text"))
            messages.append({"role": "tool", "tool_call_id": tc.id, "content": text})
    return "Stopped: too many steps (max_steps reached)."


async def main(questions: list[str]) -> None:
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            tools = (await session.list_tools()).tools
            print("Discovered tools:", [t.name for t in tools])
            schemas = [{"type": "function", "function": {
                "name": t.name, "description": t.description,
                "parameters": t.inputSchema}} for t in tools]
            for q in questions:
                print(f"\nQ: {q}")
                print("A:", await ask(session, schemas, q))


if __name__ == "__main__":
    asyncio.run(main(sys.argv[1:] or DEMO_QUESTIONS))