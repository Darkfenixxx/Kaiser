## 2026-04-06 - Replacing multiple count() with aggregate()
**Learning:** In Django views where multiple counts are calculated on the same queryset (e.g., `total = Model.objects.count()`, `subset = Model.objects.filter(condition).count()`), it performs multiple distinct SQL queries and database roundtrips, causing an N+1 like performance bottleneck on dashboard load.
**Action:** Always combine multiple `.count()` computations on a single model into a single `.aggregate()` call using `Count('id', filter=Q(...))` to reduce DB load.
