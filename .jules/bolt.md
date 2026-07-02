## 2024-07-02 - Optimize Django Queries in Dashboard Stats
**Learning:** Multiple `.count()` queries with `__date` lookups can cause N+1-like performance issues and index misses since `__date` casts timestamps dynamically.
**Action:** Replaced `__date` lookups with timezone-aware datetime ranges (`__gte` and `__lte`) and consolidated multiple `count()` calls into single queries using `aggregate(Count(..., filter=Q(...)))`.
