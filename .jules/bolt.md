## 2024-04-04 - Django ORM Aggregation
**Learning:** Replacing multiple consecutive `.count()` queries with a single `.aggregate(Count('id', filter=...))` query is vital for performance on endpoints returning stats, as network roundtrips add up fast.
**Action:** Always check if multiple queries on the same table can be bundled into an `aggregate` call.
