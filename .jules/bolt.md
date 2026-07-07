## 2024-07-07 - Django Date Lookup Index Invalidation
**Learning:** In Django, using the `__date` lookup (e.g., `timestamp__date=today`) casts the database timestamp to a date type for comparison. This prevents the database from using indexes on the `timestamp` field, potentially causing a full table scan and degrading performance on large tables like `Detection` and `Alert`.
**Action:** Replace `__date` lookups with `__gte` and `__lt` range lookups spanning the start and end of the day to ensure database indexes can be utilized.
