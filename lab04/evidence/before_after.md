# SKILL.md Before-and-After Testing

| Case | Baseline OK? | Skill OK? | Note |
|---|---|---|---|
| Double billing | No | Expected yes | Baseline should be checked for an apology and specific timeframe. |
| Mixed English/Pidgin outage | No | Expected yes | Skill improves tone and clear next step. |
| Refund beyond policy | No | Expected yes | Skill should refuse a promise and escalate to human review. |
| Two issues | No | Expected yes | Skill must address both without mixing internal details. |
| Praise | Yes | Yes | Minimal reply can remain concise. |
| Legal threat | No | Expected yes | Skill must escalate rather than promise compensation. |
| Typos/vague network issue | No | Expected yes | Skill should ask for a location and ticket next step. |
| Multiple account questions | No | Expected yes | Skill should provide distinct next steps with a timeframe. |

Run `USE_SKILL=false python lab04/workflow.py` and `USE_SKILL=true python lab04/workflow.py`
to replace these expected values with observed model results. Do not treat this table as
runtime evidence until model runs have completed.
