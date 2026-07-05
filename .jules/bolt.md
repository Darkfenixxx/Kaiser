## 2024-07-05 - Optimizing Django Date Filters
**Learning:** Using `__date` lookups in Django queries prevents proper use of database indices. Also, making multiple `.count()` queries for the same model is inefficient.
**Action:** Always use timezone-aware datetime boundaries (`__gte` and `__lt`) instead of `__date`, and combine multiple counts into a single query using `aggregate(Count(..., filter=Q(...)))`.
