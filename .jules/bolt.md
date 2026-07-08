## 2024-07-08 - Optimized Django query for get_stats
**Learning:** Using `__date` lookup in Django ORM executes a database function (`django_datetime_cast_date`), negating the use of indices. Additionally, performing separate `count()` calls results in separate queries.
**Action:** Use a datetime range (`__gte`, `__lt`) to utilize indices, and combine multiple counts using `aggregate(Count(..., filter=Q(...)))` to reduce the number of queries. Also, use `timezone.localtime(timezone.now()).date()` instead of `timezone.now().date()` to avoid UTC mismatches.
