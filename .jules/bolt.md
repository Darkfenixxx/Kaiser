## 2023-10-27 - [Django Date Filtering Performance]
**Learning:** Using `__date` lookups in Django ORM (e.g., `timestamp__date=today`) prevents the database from utilizing indexes on the datetime field because it forces a date extraction function on every row before comparison. This causes a full table scan.
**Action:** Always construct a timezone-aware datetime range for the start and end of the target period and use `__gte` and `__lt` lookups. Additionally, leverage `aggregate(Count(..., filter=Q(...)))` to combine multiple sequential queries into a single database hit.
