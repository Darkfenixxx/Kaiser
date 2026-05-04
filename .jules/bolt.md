## 2026-05-04 - Django __date filter disables index
**Learning:** Using Django's `__date` lookup on a DateTimeField forces the database to evaluate the date function on every row, disabling the use of any index on the column and causing full table scans.
**Action:** Use timezone-aware datetime range boundaries (`__gte` and `__lt`) constructed via `timezone.make_aware(datetime.combine(date, time.min))` to keep the query sargable.

## 2026-05-04 - Django multiple count() consolidation
**Learning:** Making multiple `.count()` calls on the same base queryset results in independent database hits, which creates N+1-like performance bottlenecks in API endpoints.
**Action:** Combine them into a single query using `.aggregate(total=Count('id'), subset=Count('id', filter=Q(condition)))` to reduce database hits from N to 1.
