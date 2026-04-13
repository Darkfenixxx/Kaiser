## 2026-04-13 - Optimize Django queries by avoiding `__date` lookups
**Learning:** Using `__date` lookups in Django queries casts the column to a date in the DB query, which prevents proper utilization of indexes. In addition, using `.count()` repeatedly creates multiple individual queries, slowing down endpoint load time.
**Action:** Use timezone-aware range queries (`__gte`, `__lt`) instead of `__date` and combine multiple `.count()` calls using `aggregate(Count('id'), Count('id', filter=Q(...)))` for better indexing and fewer queries.
