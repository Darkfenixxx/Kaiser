## 2025-02-12 - Database Query Optimization in Django
**Learning:** `__date` lookups in Django ORM can prevent database index utilization because the database has to extract the date from the datetime column. Multiple `count()` calls on the same queryset can be combined into a single query using `aggregate(Count('id', filter=Q(...)))`.
**Action:** Use datetime range lookups (`__gte`, `__lt`) instead of `__date` for better index utilization, and combine multiple aggregations to reduce database roundtrips. Ensure timezones are correctly handled (`timezone.localtime(timezone.now()).date()`).
