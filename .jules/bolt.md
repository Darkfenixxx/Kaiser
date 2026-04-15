
## 2026-04-15 - Django Timezone Date Quirks
**Learning:** `timezone.now().date()` in Django when `USE_TZ=True` gives the UTC date, not the local date, which can lead to off-by-one errors near midnight when comparing against localized data. Additionally, using `timestamp__date=today` forces the database to cast each row to a date (breaking indexing) and implicitly applies the local timezone to the DB's UTC timestamp.
**Action:** Use `timezone.localtime(timezone.now()).date()` to get the correct current date for localized views. Always replace `__date` queries with explicit range lookups (`__gte` and `__lt`) using `timezone.make_aware()` on the combined local date and min/max times to preserve database index usage.
