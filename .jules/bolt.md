## 2026-06-07 - Django Datetime Index Utilization & Query Combining
**Learning:** Using `__date` lookup on Datetime fields in Django (e.g. `timestamp__date=today`) disables index utilization and causes multiple separate COUNT queries when calculating stats sequentially.
**Action:** Always prefer datetime range lookups (`__gte` and `__lt`) over `__date` for index utilization, ensuring BOTH start and end boundaries are applied. Also, combine multiple counts into a single query using `aggregate(Count(..., filter=Q(...)))`.
