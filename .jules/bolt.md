## 2024-05-24 - Optimizing get_stats queries
**Learning:** Using `__date` lookups on `DateTimeField` bypasses indices due to database functions like `django_datetime_cast_date`. Combining multiple `.count()` queries into a single `.aggregate(Count(..., filter=Q(...)))` significantly reduces database roundtrips.
**Action:** Use timezone-aware `__gte` and `__lt` lookups for dates and combine aggregations.
