## 2025-03-24 - Database Indexes for Time-Series Dashboards
**Learning:** Found multiple backend queries filtering on `timestamp` and `is_alert` (e.g., in `get_recent_detections` and `get_stats`) but the models were missing database indexes. In dashboards showing time-series data or frequent filtering by boolean flags, missing indexes cause full table scans.
**Action:** Always check `models.py` for fields frequently queried using `__gte`, `__date`, or direct boolean filters and ensure they have `db_index=True`.
