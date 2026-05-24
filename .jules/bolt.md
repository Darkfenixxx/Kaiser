## 2024-05-14 - Optimize multiple independent count queries

**Learning:** When generating stats or aggregations on Django models with `filter(date_field__date=date).count()`, you perform multiple independent database queries. Combining them using `aggregate` with `Count('id', filter=Q(...))` is substantially faster. Additionally, `__date` forces Django to cast timestamps and bypass indexes; using `__gte` and `__lt` with aware datetimes uses indexes effectively.

**Action:** Replace multiple `.count()` queries filtering on the same base dataset with a single `aggregate()` query, and replace `__date` filtering with datetime range lookups (`__gte`, `__lt`) where applicable to utilize database indexes.
