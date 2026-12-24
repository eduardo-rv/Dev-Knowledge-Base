-- COUNT()
SELECT COUNT(*) AS nameCount
FROM table1;


-- SUM()
SELECT SUM(colum1) / 100.0 AS nameSum
FROM table1;


-- INNER JOIN + COUNT() + SUM()
SELECT t1.colum1, COUNT(t1.id) AS nameCount, SUM(t1.colum2) AS nameSum
FROM table1 AS t1 INNER JOIN table2 AS t2 ON t1.id = t2.foreign_k
GROUP BY t1.id, t1.colum1;
