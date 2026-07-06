## 2024-07-06 - Optimizing Date Queries in Django
**Learning:** Using `timestamp__date` in Django bypasses database indexes, leading to full table scans. Furthermore, executing multiple `.count()` queries results in separate database round-trips.
**Action:** Use datetime ranges (`timestamp__gte` and `timestamp__lt`) to utilize indexes. Combine multiple counts into a single query using `.aggregate(Count('id', filter=Q(...)))`. Also, ensure to use timezone-aware ranges (e.g., `timezone.localtime(timezone.now()).date()`).
