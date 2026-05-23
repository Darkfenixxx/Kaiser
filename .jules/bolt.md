## 2026-05-23 - Backend Multiple Count Optimization
**Learning:** Found an inefficiency in Django `get_stats` where multiple separate count queries were being made to the database, causing 4 queries when 2 would suffice. Also found timezone bugs with `.date()` vs `.localtime()`.
**Action:** Use `.aggregate(Count(..., filter=Q(...)))` to combine count queries, and use `.localtime()` to get timezone-aware date comparisons.
