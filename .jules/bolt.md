## 2026-04-21 - Optimize stats dashboard database queries
**Learning:** In Django, using `__date` lookups in ORM queries prevents the use of database indexes, leading to full table scans. Furthermore, running multiple `count()` queries on the same table sequentially is inefficient.
**Action:** When filtering by date, construct a timezone-aware datetime range (`__gte` start_of_day, `__lt` end_of_day) to enable index utilization. Combine multiple counts into a single database query using `aggregate(Count(..., filter=Q(...)))` to reduce the total number of queries.
