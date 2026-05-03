## 2026-05-03 - Combine Django queries using aggregate

**Learning:** In Django, when multiple aggregate queries share the same base filters but use different conditions (such as different counts for conditions `is_alert=False` and `level='critical'`), they can be combined into a single query using `aggregate` along with `Count` and `Q` objects. This avoids the overhead of executing multiple separate database queries. Additionally, creating a timezone-aware datetime boundary instead of using the `__date` lookup ensures better index utilization by translating to `timestamp >= boundary`.

**Action:** Before optimizing queries by replacing `__date` with timezone-aware datetime boundaries `timestamp >= boundary`, always analyze if multiple counts or aggregations across the same queryset can be consolidated using `aggregate(Count('id', filter=Q(...)))`.
