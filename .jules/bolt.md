## 2026-04-25 - [Django View Optimization - Index Usage & Aggregation]
**Learning:** Using `__date` queries natively in Django negates database indexes on `timestamp` fields. Combining queries via `.aggregate()` handles boolean logic (`is_alert=False`) natively via `Q` filters without additional overhead.
**Action:** Replace `__date` filtering with SARGable `__gte` and `__lt` lookups utilizing boundary calculation from `localtime`. Apply `aggregate()` over multiple `Count()` queries.
