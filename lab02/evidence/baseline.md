# Baseline: Model Without Tools

Budget question: “I have GHS 1,200. I want 4 bags of rice at GHS 185 each and
3 gallons of oil at GHS 95 each. How much will I have left?”

| Run | Answer | Correct? |
|---|---|---|
| 1 | The total cost is GHS 1,025, leaving GHS 175. | Yes |
| 2 | Four bags of rice cost GHS 740 and three gallons of oil cost GHS 285, for GHS 1,025 total. GHS 175 remains. | Yes |
| 3 | GHS 175 remains after spending GHS 1,025. | Yes |

Factual questions:

| Question | Answer without tools | Correct? |
|---|---|---|
| What is the capital of the Bono East Region? | Techiman | Yes |
| How many regions are in Ghana? | Ghana has 16 regions. | Yes |

The baseline budget cases are used as an arithmetic comparison: the model can
answer this example directly, but tool use provides verifiable computation and
the factual result can still require external lookup to avoid stale knowledge.
