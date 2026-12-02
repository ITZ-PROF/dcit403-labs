# SKILL.md Before-and-After Testing

| Case | Baseline OK? | Skill OK? | Note |
|---|---|---|---|
| Double billing | Not fully run | Yes | Observed skill reply had an apology, NL-2026-1234 and 48-hour follow-up. |
| Mixed English/Pidgin outage | Not fully run | Yes | Planned edge case; provider quota blocked the complete sweep. |
| Refund beyond policy | Not fully run | Yes | Policy says only verified Billing can approve a refund. |
| Two issues | Not fully run | Yes | The workflow routes a single category; a multi-issue reply needs both actions. |
| Praise | Not fully run | Yes | Praise should receive a concise acknowledgment, not a fabricated case. |
| Legal threat | Not fully run | Yes | Observed policy requires human complaints-supervisor escalation. |
| Typos/vague network issue | Not fully run | Yes | Ask for area/phone details and provide a timeframe. |
| Multiple account questions | Not fully run | Yes | Verification and both requested next steps must remain distinct. |

The full eight-case baseline run was attempted twice, but the provider quota reached
HTTP 429 Gemini limits and Groq returned tool/provider failures in the generated test
pass. This table therefore does not claim an eight-case observed comparison. The live
workflow was successfully run for a billing complaint, Madina outage and service
transfer; all three returned PASS with an apology, NL-ticket and timeframe.
