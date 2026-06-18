## 2024-06-18 - Django Query Performance
**Learning:** Using `__date` lookups in Django queries bypasses database indexes because it applies a `DATE()` function. Additionally, separate `.count()` queries can cause performance issues in dashboards.
**Action:** Use timezone-aware range lookups (`__gte` and `__lt`) to preserve index usage, and combine multiple counts into a single query using `.aggregate(Count(..., filter=Q(...)))`.
