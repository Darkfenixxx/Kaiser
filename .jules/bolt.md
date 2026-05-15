## 2026-05-15 - Django ORM __date vs Range Performance
**Learning:** Using `timestamp__date=today` in Django ORM filters forces the database to apply a date-casting function to every row's timestamp before comparison, which completely bypasses indexes on the timestamp column resulting in full table scans.
**Action:** Replace `__date` lookups with a localized datetime range lookup (`timestamp__gte` and `timestamp__lt` for the start/end of the day) to enable efficient index utilization. Combine this with `aggregate(Count(..., filter=Q(...)))` to batch multiple queries into one.
