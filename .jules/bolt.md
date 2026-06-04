## 2026-06-04 - Django Query Optimization via Aggregation and Indexing
**Learning:** Multiple distinct `.count()` queries on the same table can be significantly slow. Additionally, filtering by `timestamp__date=today` triggers a date extraction function on every row, bypassing the database indexes.
**Action:** Use `.aggregate()` with `Count` and `Q` to combine multiple filters into a single query. Replace `__date` lookups with `__gte` and `__lt` timezone-aware start and end boundaries to allow the database to efficiently use indexes.
