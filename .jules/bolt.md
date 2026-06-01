## 2026-06-01 - [Django Query Optimization]
**Learning:** Found multiple separate count queries and unoptimized __date lookups on timestamp fields causing potential N+1 query patterns and bypassing indexes.
**Action:** Replaced multiple separate count queries with aggregate(Count(..., filter=Q(...))) to combine them into fewer queries. Also replaced __date lookups with index-friendly datetime range lookups (__gte and __lt).
