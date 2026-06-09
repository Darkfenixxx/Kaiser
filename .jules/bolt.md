## 2026-06-09 - Django aggregate optimization YYYY-MM-DD
**Learning:** Using `timestamp__date` negated the timestamp index.
**Action:** Always prefer `__gte` and `__lt` range boundaries on a timezone-aware local start and end of day object over using `__date`. Additionally combine multiple separate counts using Django's `aggregate` method combined with `Count` and `Q` objects instead of using multiple `filter().count()` calls.
