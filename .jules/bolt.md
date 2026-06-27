## 2025-02-14 - Optimize Django stats query
**Learning:** Using `__date` on DateTime fields in Django prevents database index utilization, leading to full table scans. Furthermore, multiple independent `.count()` calls result in separate query executions.
**Action:** Always prefer `__gte` and `__lt` with timezone-aware datetime boundaries to preserve index usage, and combine multiple counts into a single query using `.aggregate(Count(..., filter=Q(...)))`.
