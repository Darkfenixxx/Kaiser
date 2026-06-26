## 2026-06-26 - [Backend] Optimize get_stats query performance
**Learning:** Using Django's `__date` lookup on DateTimeFields disables index usage by wrapping the column in a database function like `DATE()`. Furthermore, running multiple separate `.count()` queries on the same table causes unnecessary database roundtrips.
**Action:** Use datetime range boundaries (`__gte` and `__lt`) instead of `__date` for indexable lookups, and combine multiple counts on the same model into a single query using `.aggregate(total=Count('id'), subset=Count('id', filter=Q(...)))`.
