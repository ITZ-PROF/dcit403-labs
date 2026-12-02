# Lab 3: Percepts and Actions as Tools: Function Calling and MCP: Concept Check

Answer in your own words before the Wednesday session (independent work). Your answers feed Section 2 of your lab report (Concept and classical root).

## Q1. List one advantage and one disadvantage of native function calling compared with the Lab 2 text protocol.

_Your answer:_ An advantage is that tool names and argument schemas are enforced by the
API, so the model produces structured `tool_calls` and parsing is much less fragile.
A disadvantage is that it depends on provider support and can fail or be unavailable
for some models or providers.


## Q2. In MCP, what is the difference between a tool and a resource? Give a pharmacy example of each.

_Your answer:_ A tool is an executable function the agent can call, while an MCP resource is
read-only contextual data exposed for retrieval. In the pharmacy, `check_stock` is a
tool that can run a query and return matching rows; a resource could expose the whole
stock catalogue or its current summary for a client to read.


## Q3. Why should `record_sale` check the quantity even though the system prompt already says "never oversell"?

_Your answer:_ The prompt is not a security boundary: models can misunderstand instructions,
produce bad arguments or be prompted indirectly. `record_sale` must validate quantity
and available stock in code so an oversale or non-positive quantity is rejected even
if the model incorrectly attempts it.


## Q4. Which messages in the worked example are percepts?

_Your answer:_ Message 3 is a percept because it is the tool result returned to the model.
The user's message 1 is also an input percept, and message 2 is the model's action
decision. Message 4 is the final text actuator.

