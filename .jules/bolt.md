## 2026-05-12 - Database Query Optimization Using Aggregation and Range Lookups
**Learning:** In Django, chaining multiple `.count()` queries can lead to unnecessary database overhead. Furthermore, using `__date` lookups bypasses database indexes because it forces a conversion function on the timestamp column.
**Action:** Consolidate multiple counting operations using Django's `.aggregate()` with `Count(..., filter=Q(...))` and replace `__date` lookups with timezone-aware datetime ranges (`__gte` and `__lt`) to fully leverage database indexes and minimize query count.
