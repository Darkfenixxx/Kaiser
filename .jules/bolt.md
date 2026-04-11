## 2024-04-11 - Optimize get_stats queries
**Learning:** Django's `__date` lookup on DateTimeFields can bypass database indexes because it extracts the date from the datetime before comparison. Also, multiple `.count()` queries can be combined into a single query using `aggregate(Count(..., filter=Q(...)))` to reduce database roundtrips.
**Action:** Prefer `__gte` and `__lt` range queries instead of `__date` for better index usage, and use `aggregate()` to batch count queries.
