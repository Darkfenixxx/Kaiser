## 2026-05-28 - Django Query Performance: Avoid __date and Separate Counts
**Learning:** Using `__date` lookup on a DateTimeField in Django prevents the database from using indexes efficiently, requiring a full table scan or casting. Furthermore, running multiple separate `.count()` queries on the same filtered dataset is a performance bottleneck.
**Action:** Always prefer `__gte` and `__lt` range lookups with timezone-aware datetimes over `__date`. Additionally, combine multiple `.count()` queries into a single query using `.aggregate(Count('id', filter=Q(...)))`.
