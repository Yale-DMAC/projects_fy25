-- Will Nyarko, 2026-12-17. Proposed Oracle check for a future investigation.
-- Run against a Voyager reporting database. The historical export query is
-- preserved in get_blank_call_num_mssa_holdings.sql.
-- For each location, null_count + spaces_only_count = inclusive_count.
-- Oracle TRIM removes ordinary spaces by default. Literal 'None' stays populated.
SELECT m.location_id,
       COUNT(CASE WHEN m.display_call_no IS NULL THEN 1 END) AS null_count,
       COUNT(CASE WHEN m.display_call_no IS NOT NULL
                   AND TRIM(m.display_call_no) IS NULL THEN 1 END) AS spaces_only_count,
       COUNT(CASE WHEN TRIM(m.display_call_no) IS NULL THEN 1 END) AS inclusive_count
FROM mfhd_master m
WHERE m.location_id IN (
    SELECT location_id FROM location WHERE location_code = 'lsfmssr'
)
GROUP BY m.location_id;
