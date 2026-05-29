## 2026-05-29 - Django __date filter performance
**Learning:** Using `__date` on datetime fields in Django bypasses database indexes because it applies a database function to every row before comparison. Furthermore, doing multiple independent `.count()` queries creates multiple round-trips.
**Action:** Use range queries (`__gte`, `__lt`) for index utilization on dates, and aggregate multiple conditional counts into a single query using `aggregate(Count(..., filter=Q(...)))`.
