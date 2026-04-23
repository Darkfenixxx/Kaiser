
## 2026-04-23 - [Optimized Django Stats Query]
**Learning:** `timezone.now().date()` can return the UTC date instead of the local timezone date, leading to off-by-one errors for requests near midnight. Filtering using `timestamp__date=today` forces a function evaluation on the database column, which prevents it from using indexes on `timestamp`.
**Action:** Always construct timezone-aware `today_start` and `tomorrow_start` bounds using `timezone.make_aware` combined with local time dates, and use range queries (`__gte`, `__lt`) to utilize indexes and combine multiple aggregations with `Q` objects.
