## 2026-04-30 - [Optimize DB Queries by Avoiding __date]
**Learning:** In Django, using `timestamp__date` forces the database to perform a sequence scan rather than utilizing index scans. Even if `timestamp` is indexed, extracting the date circumvents this.
**Action:** When filtering by a specific date, always establish a timezone-aware boundary utilizing `__gte` and `__lt` (e.g. `today_start` and `today_end`), and aggregate identical count operations using `Count(..., filter=Q(...))` rather than distinct sequential queries.
