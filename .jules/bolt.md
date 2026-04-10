## 2026-04-10 - Django date lookups prevent index usage
**Learning:** Using `__date=today` on a Django DateTimeField prevents the database from using an index on that column because it relies on non-sargable database functions.
**Action:** Always use a range lookup (`__gte=start_of_day, __lt=start_of_next_day`) instead of `__date` when querying large datasets by date.
