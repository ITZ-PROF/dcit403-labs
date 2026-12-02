# Lab 2: Architectures: A ReAct Agent From Scratch: Concept Check

Answer in your own words before the Wednesday session (independent work). Your answers feed Section 2 of your lab report (Concept and classical root).

## Q1. Classify a thermostat, a chess engine and a ReAct agent as reactive, deliberative or hybrid, with one reason each.

_Your answer:_ A thermostat is reactive because a current temperature reading directly
triggers heating or cooling with no long-term plan. A chess engine is deliberative
because it searches possible future states and chooses a move from a plan. A ReAct
agent is hybrid because it can react to each Observation but also uses Thoughts to
plan and adjust across steps.


## Q2. In the trace above, which lines are percepts, and which are actions?

_Your answer:_ The percepts are the initial user question and each Observation result
returned after a tool call. The Actions are each model-declared `calculator` or
`finish` selection, because they choose what the code should do; the code executes
the tool call.


## Q3. Why do we pass `stop=["Observation:"]` when calling the model?

_Your answer:_ `stop=["Observation:"]` prevents the model from inventing the result of a
tool and continuing as though the tool had already returned data. The code supplies
real observations after it executes the selected action.


## Q4. Map the trace above to the BDI terms belief, desire and intention.

_Your answer:_ The budget, the tool results and the conversation so far form the agent's
beliefs. The desire is to calculate the remaining budget correctly. The intention
is the committed plan expressed in the Thoughts: calculate total cost, subtract it
from GHS 1,200, then finish with GHS 175.

