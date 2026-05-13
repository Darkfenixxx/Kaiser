## 2024-05-24 - Django Date Range Lookups vs __date
**Learning:** In Django, using `timestamp__date=today` converts to `DATE(timestamp)` in SQL, bypassing indexes on the `timestamp` column and resulting in full table scans. Using aggregate functions with filters combines multiple queries into one.
**Action:** Replace `timestamp__date=today` queries with explicit start/end datetime boundary filters (`__gte` and `__lte` or `__lt`) to utilize indexes properly, and use `.aggregate(Count(..., filter=Q(...)))` to collapse multiple single-count queries into one.
