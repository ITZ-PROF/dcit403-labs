from pathlib import Path

from react_agent import run_agent


ROOT = Path(__file__).resolve().parent
EVIDENCE = ROOT / "evidence"


CASES = [
    (
        "trace_budget",
        "I have GHS 1,200. I want 4 bags of rice at GHS 185 each and 3 gallons of oil at GHS 95 each.",
        [
            "Thought: Add the rice and oil costs.\nAction: calculator\nAction Input: 4*185+3*95",
            "Thought: Subtract the total from the budget.\nAction: calculator\nAction Input: 1200-1025",
            "Thought: I have the answer.\nAction: finish\nAction Input: GHS 175 will remain.",
        ],
    ),
    (
        "trace_multitool",
        "How much would 2 Accra bus tickets cost at GHS 12 each, and what is Accra?",
        [
            "Thought: Calculate the fare.\nAction: calculator\nAction Input: 2*12",
            "Thought: Look up Accra.\nAction: wiki_lookup\nAction Input: Accra",
            "Thought: Combine the calculated fare and the city fact.\nAction: finish\nAction Input: The fare is GHS 24. Accra is Ghana's capital and largest city.",
        ],
    ),
    (
        "trace_missing_wikipedia",
        "Tell me about the fictional place Ketascope.",
        [
            "Thought: Search for the place.\nAction: wiki_lookup\nAction Input: Ketascope",
            "Thought: The lookup found no page, so I should state that.\nAction: finish\nAction Input: I could not find a Wikipedia page for Ketascope.",
        ],
    ),
    (
        "trace_no_tool",
        "What is 2 plus 2?",
        [
            "Thought: This is a direct answer.\nAction: finish\nAction Input: 4",
        ],
    ),
    (
        "trace_badly_worded",
        "please maybe thing budget fish",
        [
            "This is not in the required format.",
            "Thought: I need to clarify the task.\nAction: finish\nAction Input: Please state the amount and what needs to be calculated.",
        ],
    ),
    (
        "trace_unknown_action",
        "What is GHS 100 minus GHS 25?",
        [
            "Thought: Try the subtraction.\nAction: mystery_tool\nAction Input: 100-25",
            "Thought: Use the calculator after the unknown action failure.\nAction: calculator\nAction Input: 100-25",
            "Thought: The subtraction is complete.\nAction: finish\nAction Input: GHS 75",
        ],
    ),
]


for name, question, replies in CASES:
    output = run_agent(
        question,
        max_steps=6,
        trace_file=EVIDENCE / f"{name}.txt",
        fake_replies=replies.copy(),
    )
    print(f"{name}:")
    print(output)
