SET memory_limit='2770MB';
SET temp_directory='__TMP__';
.timer on
COPY (SELECT * FROM (WITH src AS NOT MATERIALIZED (SELECT * FROM read_parquet('__PQ__')),
small AS NOT MATERIALIZED (SELECT * FROM (VALUES (1, 'North', 'Avery Cole'),
(2, 'South', 'Jordan Diaz'),
(3, 'East', 'Sam Patel'),
(4, 'West', 'Riley Chen'),
(5, 'Central', 'Morgan Lee')) AS t("__tr_row", "Region", "Manager")),
s_joined AS NOT MATERIALIZED (WITH lr AS (SELECT *, "__tr_row" AS __tr_lk FROM src), rr AS (SELECT *, "__tr_row" AS __tr_rk FROM small) SELECT *, __tr_part=1 AS __tr_lo, __tr_part=2 AS __tr_ro FROM (SELECT 0 AS __tr_part, l.__tr_lk AS __tr_a, r.__tr_rk AS __tr_b, l."Invoice ID" AS "Invoice ID", l."Customer ID" AS "Customer ID", l."Invoice Date" AS "Invoice Date", l."Currency" AS "Currency", l."Amount" AS "Amount", l."Product Line" AS "Product Line", l."Region" AS "Region", l."Status" AS "Status", l."Intercompany" AS "Intercompany", l."Days Out" AS "Days Out", l."Notes" AS "Notes", r."Manager" AS "Manager" FROM lr l JOIN rr r ON l."Region" IS NOT DISTINCT FROM r."Region" UNION ALL BY NAME SELECT 1 AS __tr_part, l.__tr_lk AS __tr_a, 0 AS __tr_b, l."Invoice ID" AS "Invoice ID", l."Customer ID" AS "Customer ID", l."Invoice Date" AS "Invoice Date", l."Currency" AS "Currency", l."Amount" AS "Amount", l."Product Line" AS "Product Line", l."Region" AS "Region", l."Status" AS "Status", l."Intercompany" AS "Intercompany", l."Days Out" AS "Days Out", l."Notes" AS "Notes" FROM lr l WHERE NOT EXISTS (SELECT 1 FROM rr r WHERE l."Region" IS NOT DISTINCT FROM r."Region")))
SELECT * FROM s_joined ORDER BY "__tr_part" NULLS FIRST, "__tr_a" NULLS FIRST, "__tr_b" NULLS FIRST) LIMIT 1001) TO '__OUT__' (FORMAT json, ARRAY true);
