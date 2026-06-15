## 2026-06-15 - Optimize multiple count queries
**Learning:** Multiple `.count()` queries on the same model with different filters cause multiple separate trips to the database. Also, using `__date` on a datetime field prevents the database from using indexes efficiently.
**Action:** Use `.aggregate(Count(..., filter=Q(...)))` to combine counts into a single query. Use datetime range lookups (`__gte` and `__lte`) with timezone-aware datetime objects instead of `__date` for better index utilization.
