# S2 extraction errors

All 5 outputs passed Pydantic validation. Two types matched the answer key (1 and 5). For snippet 5, the schema forced a category even though the article described no disruption.

| # | Fields that differ from the answer key | Quote word for word? | Whole snippet? | Anything invented? |
|---|---|---|---|---|
| 1 | Severity was 2 instead of 3. The extent of the delay is unclear. | Yes | Yes | No |
| 2 | Type was `transport_disruption` instead of `factory_incident`. The quote describes the delay but omits the machinery failure. | Yes | No | No |
| 3 | Type was `transport_disruption` instead of `other`. Expected `event_date=None`. | Yes | Yes | Yes. The model turned “last week” into 2023-03-01. |
| 4 | Type was `factory_incident` instead of `natural_disaster`. The model omitted Brazil and coffee. | Yes | Yes | No |
| 5 | The model omitted Microsoft and Dublin, Ireland. It returned the string `"null"` as evidence. | No | No | Yes. The office opening was a false positive, and “null” does not appear in the article. |
