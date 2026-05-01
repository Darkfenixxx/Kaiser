## 2026-05-01 - Optimizing Django Date Lookups
**Learning:** Using `timestamp__date=today` in Django ORM filters bypasses database indexes because it requires casting the timestamp to a date at runtime, often causing a full table scan.
**Action:** Use timezone-aware datetime ranges (`timestamp__gte=start_of_day`, `timestamp__lt=end_of_day`) combined with `aggregate(Count(..., filter=Q(...)))` to utilize indexes and combine multiple queries into one.
