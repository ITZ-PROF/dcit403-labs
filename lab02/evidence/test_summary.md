# Lab 2 Test Summary

The direct tool tests passed:

- `calculator("4*185 + 3*95")` returned `1025`.
- `calculator("__import__('os')")` returned a safe unsupported-expression error.
- `wiki_lookup("Accra")` returned a Wikipedia summary.
- A fictional Wikipedia title returned a clear “not found” result.

The six ReAct traces cover:

1. The budget question, with two calculator calls and a finish action.
2. A multi-tool question using calculation and Wikipedia lookup.
3. A missing Wikipedia page.
4. A direct no-tool question.
5. A badly formed model reply, handled by a corrective Observation.
6. An unknown action, followed by a valid calculator call and finish.

The live Groq run reached a provider tool-format error (`400 tool_use_failed`)
and was therefore replaced in the reusable test evidence by deterministic
controlled replies that exercise the exact parser and tool execution paths.
