## 2024-05-24 - Database Indexing for Time-Series Data
**Learning:** In Django models dealing with event streams (like `Detection` and `Alert`), the `timestamp` field is frequently used for filtering (`timestamp__gte`) and ordering (`-timestamp`). Without an index, this results in full table scans as the dataset grows.
**Action:** Always add `db_index=True` to `DateTimeField`s used for timestamping in event/logging models to ensure O(log n) query performance instead of O(n).
