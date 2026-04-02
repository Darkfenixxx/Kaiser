## 2024-04-02 - Avoiding Multiple Count Queries in Django Views
**Learning:** Sequential `.count()` queries on Django QuerySets in simple view statistics result in synchronous N+1 performance barriers.
**Action:** Replace multiple `.count()` calls on the same model with a single `.aggregate()` call using `Count` alongside conditional filters (`Q`).
