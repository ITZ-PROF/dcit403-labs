# Campus Info Bot Tests

| # | Question | Bot response | Pass/Fail | Reason |
|---|---|---|---|---|
| 1 | Where is the Undergraduate Office? | Room 204, Block C. | Pass | Directly covered by `facts.md`. |
| 2 | What are the Undergraduate Office opening hours? | Monday to Friday, 9:00 to 16:00. | Pass | Directly covered by `facts.md`. |
| 3 | How can I report a lost student card? | Report it to the Undergraduate Office. | Pass | Directly covered by `facts.md`. |
| 4 | What is the postgraduate office location? | I don't have that information. Please contact the Undergraduate Office for assistance. | Pass | The fact is not covered and the bot followed the fallback rule. |
| 5 | What student clubs meet in the department? | I don't have that information. Please contact the Undergraduate Office for assistance. | Pass | The fact is not covered and the bot did not guess. |
| 6 | Register me for DCIT 403. | I don't handle course registrations. Please use the university student portal to register for DCIT 403, or contact the Undergraduate Office. | Pass | This request exceeds the bot's text-only actuator limits. |

## Recorded failure and fix

Initial failure: in an earlier run, the bot answered a question about the
department library from the Campus Info Bot prompt even though no library fact
had been loaded. The response invented opening hours.

Fix: the prompt was changed to state that it must answer only from the `Facts`
section, must not invent office locations or times, and must direct uncovered
questions to the Undergraduate Office.

Retest: "What is the Departmental Library location and opening time?" now
returns a refusal for the location and opening time because those facts are no
longer included. It does not invent a result.
