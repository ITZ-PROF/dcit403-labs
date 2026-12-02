# Lab 3 Test Summary

Direct tool tests passed:

- `check_stock("amoxicillin", "500mg")` returned 40 packs.
- `get_price("paracetamol", "500mg", 2)` returned GHS 16.00.
- `list_expiring(60)` returned matching items.
- A sale of 1 pack reduced stock from 40 to 39.
- An oversale of 100000 packs was refused.
- A quantity of 0 was refused.

Live MCP client tests succeeded for tool discovery and:

- Amoxicillin stock lookup.
- Expiry lookup.
- Paracetamol price lookup.
- Sale of 1 pack.

The live model had one provider validation failure for `search_items` when it
called the tool without the required `query` argument. The client now catches
model/provider errors and also supplies the question as a fallback query only
for a missing `search_items.query`.
