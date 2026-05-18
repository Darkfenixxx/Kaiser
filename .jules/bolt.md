## 2024-05-18 - Optimized Django query for today's stats
**Learning:** In the `get_stats` API view, using multiple individual `.filter(timestamp__date=today).count()` triggers separate database queries for each count, and `__date` lookups prevent the use of indexes on the datetime column.
**Action:** Replace multiple `.count()` queries with a single query using `.aggregate(Count('id', filter=Q(...)))` and optimize the query by replacing the `__date` lookup with a datetime range (`timestamp__gte` and `timestamp__lt`) combined using `start_of_day` and `end_of_day`.
