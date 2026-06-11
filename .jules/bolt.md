## 2025-02-18 - Optimize Django Date Queries
**Learning:** Using `__date` in Django lookups prevents index usage and can cause full table scans.
**Action:** Replace `__date` lookups with timezone-aware datetime range lookups (`__gte` and `__lt`), and combine multiple separate `count()` queries into a single query using `aggregate(Count(..., filter=Q(...)))`.
