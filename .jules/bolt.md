## 2025-02-24 - Django Stats Query Optimization
**Learning:** In Django, using `timestamp__date=today` prevents the database from using indexes efficiently and doing multiple `.count()` queries can lead to unnecessary database roundtrips.
**Action:** Use timezone-aware range queries (`timestamp__gte` and `timestamp__lt`) for better index utilization, and combine multiple counts into a single query using `.aggregate()` with `Count` and `Q` objects to significantly reduce database overhead.
