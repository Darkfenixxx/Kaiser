
## 2024-06-24 - Optimizing Django Date Queries & Counts
**Learning:** Avoid `__date` filtering which prevents index usage, and prefer multiple `Count` objects with `Q` objects inside an `aggregate` to avoid repeated database hits. In this codebase, the server uses 'America/Mexico_City' (`USE_TZ=True`), so always use `timezone.localtime(timezone.now()).date()` to construct timezone-aware boundaries using `make_aware` with `datetime.combine`.
**Action:** Replace `__date` lookups with `__gte` and `__lt` range filters, ensuring BOTH boundaries are applied. Batch multiple counts from the same table into a single `aggregate` call.
