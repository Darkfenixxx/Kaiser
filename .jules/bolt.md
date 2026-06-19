## 2026-06-19 - Django Query Optimization via Aggregation and Range Lookups
**Learning:** Using `__date` in Django ORM filters causes the database to evaluate a date function on every row, defeating index utilization and slowing down queries. Additionally, running multiple separate `.count()` queries results in inefficient database round trips.
**Action:** Combine multiple counts into a single query using `.aggregate(Count(..., filter=Q(...)))`. Always replace `__date=today` queries with bounded index-friendly range lookups using `__gte=today_start` and `__lt=today_end`.
