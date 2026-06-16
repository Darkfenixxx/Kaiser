## 2026-06-16 - Optimize Django query counting with aggregate and datetime ranges
**Learning:** The previous implementation used multiple separate `.count()` queries with `__date` lookups. `__date` lookups in Django can break index usage as they cast the field for comparison. Furthermore, performing multiple queries was inefficient.
**Action:** Replaced `__date` with timezone-aware datetime range lookups (`__gte` and `__lt`) and combined multiple counts into single queries using `.aggregate(Count(..., filter=Q(...)))`.
