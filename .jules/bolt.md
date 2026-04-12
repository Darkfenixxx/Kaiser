## 2024-04-12 - Database Query Optimization using Aggregation and Date Ranges

**Learning:** When retrieving statistics for a given day in Django, using `.filter(timestamp__date=today)` performs a full table scan because it applies the `__date` function on each row before comparison, preventing the use of indexes. Furthermore, executing multiple `.count()` queries on the same table incurs multiple database round-trips.

**Action:** Replace `__date` with a range lookup using `__gte` (start of day) and `__lt` (start of next day) to leverage database indexes. Combine multiple counting conditions into a single database hit using `.aggregate()` combined with `Count` and `Q` objects for condition filtering.
