
# Campus Info Bot: PEAS

| PEAS element | Description |
|---|---|
| **Performance measure** | Give concise, correct answers from the supplied facts; admit gaps; direct uncertain questions to the Undergraduate Office; never reveal personal information or perform actions the bot is not authorised to do. |
| **Environment** | A terminal chat with new students, the fictional department facts in `facts.md`, and the department office as the fallback. |
| **Actuators** | Send text replies and point users to the department office. The bot cannot register students, change records, make bookings, send email, or call other systems. |
| **Sensors** | Text entered by the user and the conversation history maintained in the terminal process. |

## Environment properties

| Property | Classification | Justification |
|---|---|---|
| Observability | Partially observable | The bot sees typed messages and loaded facts, but not account records, the user's intentions, or unrecorded office information. |
| Deterministic/stochastic | Stochastic | A student's wording is unpredictable, and the language model can produce slightly different replies, although temperature is set to 0. |
| Episodic/sequential | Sequential | Earlier turns can change the meaning of a follow-up, so the bot keeps and sends the full conversation history. |
| Static/dynamic | Dynamic | The environment can change because the user sends new messages while a turn is running; office facts are otherwise static during the conversation. |
| Discrete/continuous | Discrete | Interactions are separate text turns. |
| Agent count | Multi-agent | The bot interacts with a student and, for unresolved questions, the department office or another authorised person. |
