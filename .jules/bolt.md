## 2024-07-04 - Django Query Aggregation and Index Usage
**Learning:** Using `__date` lookups in Django ORM prevents the database from using indexes efficiently by applying a `DATE()` function, which can cause full table scans. Furthermore, multiple independent `.count()` calls result in separate database queries.
**Action:** Always prefer datetime range lookups (`__gte`, `__lt`) instead of `__date`. Combine multiple independent `.count()` calls on the same model into a single query using `.aggregate(Count('id', filter=Q(...)))`.
