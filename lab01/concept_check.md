# Lab 1: Agents Then and Now: PEAS and Your First LLM Call: Concept Check

Answer in your own words before the Wednesday session (independent work). Your answers feed Section 2 of your lab report (Concept and classical root).

## Q1. Give the PEAS description of a self-checkout machine at a supermarket.

_Your answer:_ Performance: weigh items accurately, complete the transaction, minimise
errors and prevent unauthorised use. Environment: supermarket checkout lane,
items and a payment terminal. Actuators: a touch screen, scale, barcode scanner
output, receipt printer and card or mobile-money payment interface. Sensors:
barcode scanner, weighing scale, payment terminal and inputs from the shopper.


## Q2. Is the Campus Info Bot's environment episodic or sequential? Justify your answer using what the bot needs to remember.

_Your answer:_ Sequential. A follow-up such a "What are their opening hours?" depends on
previously named office, while another user's prior questions should not change
the new response. The bot therefore needs conversation history as a belief state.


## Q3. Which part of an LLM agent plays the role of the percept sequence?

_Your answer:_ The `messages` list is the percept sequence: it contains the system prompt,
the conversation history and the latest user message sent to the model on each turn.


## Q4. An agent gives a wrong office location because its facts block was out of date. Was it irrational? Explain.

_Your answer:_ No. Rationality is based on the expected action given the built-in knowledge
available to the agent. It lacked current information because the facts block was
outdated, so it could make a wrong choice while still following its rules. The
fault is with the stale environment knowledge and not irrationality itself.

