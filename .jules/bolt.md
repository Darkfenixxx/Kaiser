## 2024-05-14 - Optimizing Django count queries with Q objects and datetime range lookups

**Learning:** Combining multiple count queries into a single `.aggregate()` with conditional counts using `Q()` combined with a range-based index-friendly datetime lookup (using `__gte` and `__lt` instead of `__date`) is a great win for backend performance and reduces database load. The application is configured to a specific timezone (`USE_TZ=True`), so making the bounds of the query timezone aware ensures time isn't incorrectly filtered compared to `UTC`.
**Action:** When I encounter `__date=` filtering combined with multiple consecutive query operations over the same table and timeframe, I should refactor to use explicit range lookups coupled with `.aggregate(Count(..., filter=Q(...)))`.
