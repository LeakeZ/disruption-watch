# S2 extraction errors

All 5 outputs passed Pydantic validation. Two types matched the answer key (1 and 5). For snippet 5, the schema forced a category even though the article described no disruption.

| # | Fields that differ from the answer key | Quote word for word? | Whole snippet? | Anything invented? |
|---|---|---|---|---|
| 1 | Severity was 2 instead of 3. The extent of the delay is unclear. | Yes | Yes | No |
| 2 | Type was `transport_disruption` instead of `factory_incident`. The quote describes the delay but omits the machinery failure. | Yes | No | No |
| 3 | Type was `transport_disruption` instead of `other`. Expected `event_date=None`. | Yes | Yes | Yes. The model turned “last week” into 2023-03-01. |
| 4 | Type was `factory_incident` instead of `natural_disaster`. The model omitted Brazil and coffee. | Yes | Yes | No |
| 5 | The model omitted Microsoft and Dublin, Ireland. It returned the string `"null"` as evidence. | No | No | Yes. The office opening was a false positive, and “null” does not appear in the article. |

# S3 Google News RSS observations

On 2026-12-30, both local runs fetched 400 articles across four queries. The four saves added 400, 0, 0 and 0 rows. SQLite retained 400 unique URLs.

- **Ambiguous search terms.** `port strike` matches military strikes as well as labour disputes. The first three results covered the same military strike in Havana. Keep the query unchanged to test the S5 relevance filter.
- **Proposed S6 rule.** Count reports of supply disruption or damage that threatens port operations as relevant. A political reaction alone is insufficient. Flag uncertainty when the headline gives too little detail.
- **Duplicate stories.** The unique URL hash prevents repeated links. Different publishers can cover the same event at different URLs, so 400 rows may represent fewer than 400 events.
- **Headline-only input.** The sampled RSS summary repeated the headline and publisher in HTML without the article body. S5 can only use the headline stored in `Article.text` for now.
- **Google News links.** The first three URLs pointed to Google News. Store the publisher separately and remove only the exact trailing ` - {source}` from the title.
