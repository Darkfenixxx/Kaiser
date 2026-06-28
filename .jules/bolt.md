## 2026-06-28 - Optimizing multiple count queries in Django
**Learning:** Performing multiple `.count()` queries on the same model is highly inefficient, as it triggers multiple round trips to the database. Additionally, using `__date` lookup negates index usage on datetime fields.
**Action:** Replace multiple `.count()` queries with a single query using `.aggregate(Count(..., filter=Q(...)))`. Furthermore, replace `__date` lookups with `__gte` and `__lt` range lookups on timezone-aware datetimes to preserve index utilization.
