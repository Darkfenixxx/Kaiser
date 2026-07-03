## 2026-07-03 - Database query optimization with Aggregation and Datetime Boundaries
**Learning:** Using multiple `.count()` queries with `__date` lookups forces the database to evaluate each count sequentially and potentially bypasses indexes.
**Action:** Combine multiple counts into a single query using `aggregate(Count(..., filter=Q(...)))`. Prefer datetime range lookups (`__gte` and `__lt`) over `__date` for index utilization, ensuring BOTH start and end boundaries are applied.
