# Lab 4: Defined Workflows and Reusable Agent Skills (SKILL.md): Concept Check

Answer in your own words before the Wednesday session (independent work). Your answers feed Section 2 of your lab report (Concept and classical root).

## Q1. A bank wants every loan enquiry classified as personal, business or mortgage and answered by a specialist template. Which pattern is this? Workflow or agent?

_Your answer:_ This is routing in a defined workflow, not an agent choosing its own
steps. The bank classifies each loan enquiry and sends it to the matching specialist
template.


## Q2. Name the five workflow patterns and give a one-line Ghanaian business example of each.

_Your answer:_ 1. Prompt chaining: draft a Ghanaian market-menu description, then proofread it.
2. Routing: send a personal, business or mortgage loan enquiry to a specialist desk.
3. Parallelisation: check an electricity outage and a customer's unpaid balance at once.
4. Orchestrator-worker: split a travel booking into route, hotel and transport workers.
5. Evaluator-optimizer: draft a complaint reply, evaluate it against policy, and revise it if needed.


## Q3. Why is the `description` field the most important line in a SKILL.md?

_Your answer:_ The description tells the system when to discover and load the skill. A clear,
specific description lets a skill be reused correctly instead of competing with unrelated
instructions or prompts.


## Q4. Should "look up a customer's balance" be a skill or a tool? Why?

_Your answer:_ It should be a tool. Looking up a balance performs a read or secure data operation
with parameters; the reusable skill is for know-how about handling the task consistently,
not for fetching the balance itself.

