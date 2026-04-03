## 2024-05-24 - Database index for time-series querying
**Learning:** Adding indexes to frequently-queried Django model fields (like timestamp in logs and alerts) significantly speeds up filtering and ordering, directly mitigating the missing index backend performance bottleneck.
**Action:** When identifying performance issues on the backend, check if fields used in the default ordering (e.g., `-timestamp`) have `db_index=True`.
