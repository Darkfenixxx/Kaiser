## 2026-06-02 - Django __date lookups performance
**Learning:** Using `__date` lookups in Django queries on DateTimeFields prevents the use of database indexes. Also, multiple separate `count()` queries can be inefficient.
**Action:** Replace `__date` lookups with timezone-aware datetime ranges (`__gte` and `__lt`) to utilize indexes. Combine multiple counts into a single query using `aggregate(Count(..., filter=Q(...)))`.
