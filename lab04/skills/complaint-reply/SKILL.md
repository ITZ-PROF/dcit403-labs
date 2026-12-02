---
name: complaint-reply
description: Drafts consistent, policy-compliant replies to NetLink Ghana customer complaints. Use when a complaint has been classified and a customer-facing response is required.
---
# Complaint Reply

## Scope
Use this skill only after a complaint has been classified and routed. It covers initial
customer replies and revisions. It does not investigate systems, change account data,
promise compensation, or replace a human for threats or legal action.

## Inputs
- Complaint text
- Category: billing, network, account, or other
- Sentiment: positive, neutral, negative, or angry
- Team and next steps
- Any evaluator revision reason

## Steps
1. Read the complaint and identify the customer's main issue.
2. State a genuine apology without assigning blame.
3. Use plain English and acknowledge the customer's frustration when appropriate.
4. Assign a ticket number exactly in the format `NL-YYYY-NNNN`.
5. Give one specific next step with a clear timeframe.
6. Keep the reply concise and avoid unsupported promises.

## Output format
Write 2 to 5 short sentences. The reply must contain:
- An apology
- The ticket number
- A next step and timeframe
- No internal team jargon

## Constraints
- Be polite and calm, even when the customer is angry.
- Do not blame the customer or expose internal security details.
- Do not promise a refund or credit unless policy.md allows it.
- Never ask for passwords, PINs or full card details.
- Escalate threats or legal action to the human complaints team immediately.
- For abusive language, address the issue and do not repeat or mirror the abuse.

## Examples
See `examples/good_reply.md`.

## References
Read `references/policy.md` before discussing refunds, compensation or timelines.
