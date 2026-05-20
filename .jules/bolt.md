## 2026-05-20 - Optimizing Django aggregate queries and avoiding __date

**Learning:** When getting statistics based on date ranges in Django, using `__date` avoids database indexes and scans the whole table. Performing separate `.count()` calls triggers multiple separate queries.
**Action:** Replace `__date` lookups with a datetime range (`__gte` and `__lt`) constructed with timezone-aware datetimes. Additionally, batch multiple counts for the same table into a single query using `.aggregate(total=Count('id'), subset=Count('id', filter=Q(condition=value)))`. This allows a single trip to the database while efficiently utilizing indexes.
