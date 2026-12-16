-- Compare citation snapshots from OpenAlex
-- Run each statement separately in a fresh development database.

CREATE TABLE unishop.citations (id TEXT PRIMARY KEY, previous BIGINT, latest BIGINT);

INSERT INTO unishop.citations VALUES ('A', 12, 17), ('B', 100, 102), ('C', 7, 6);

SELECT id, latest
FROM unishop.citations
ORDER BY latest DESC;

SELECT id, latest - previous AS change_count
FROM unishop.citations
ORDER BY change_count DESC;
