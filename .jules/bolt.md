
## 2026-05-02 - Optimize Django Queries: Range vs Date
**Learning:** Using `timestamp__date=today` in Django querysets applies a database function `DATE(timestamp)` to every row to check equality, effectively causing a full table scan and bypassing indexes on the `timestamp` field.
**Action:** Always prefer datetime range lookups (`__gte` and `__lt`) instead of `__date` to allow correct database index utilization, and combine counts using `aggregate(Count(..., filter=Q(...)))`.
