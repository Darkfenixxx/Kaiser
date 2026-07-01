## 2026-07-01 - Optimize Django count queries in get_stats
**Learning:** Using multiple `.count()` queries with `__date` filters in Django causes multiple database roundtrips and prevents index utilization.
**Action:** Combine counts into a single `.aggregate()` query using `Count` and `filter=Q(...)`, and replace `__date` lookups with timezone-aware datetime range lookups (`__gte` and `__lt`) to improve database efficiency.
