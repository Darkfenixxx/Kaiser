## 2024-06-21 - [Optimize get_stats multiple count queries]
**Learning:** Using multiple separate `.count()` queries, especially with `__date` lookups, leads to unnecessary database hits and poor index utilization. The unindexed `__date` lookup requires a full table scan.
**Action:** Combine multiple related `.count()` queries into a single database query using Django's `aggregate(Count('id'), Count('id', filter=Q(...)))`. Additionally, replace `__date` lookups with a datetime range (`__gte` and `__lte`) bounded from `time.min` to `time.max` for better index utilization.
