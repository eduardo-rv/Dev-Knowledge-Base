PRAGMA foreign_keys = ON;   -- active strict validation

CREATE TABLE IF NOT EXISTS table1
(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    colum1 TEXT NOT NULL,
    colum2 INTEGER NOT NULL DEFAULT 1 CHECK(colum2 IN(1, 2)),
    colum3 INTEGER NOT NULL CHECK(colum3 >= 0)
)

CREATE TABLE IF NOT EXISTS table2
(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    colum1 TEXT NOT NULL UNIQUE,
    colum2 TEXT NOT NULL CHECK(colum2 IN('value1', 'value2', 'value3')),
    foreign_k INTEGER NOT NULL,
    FOREIGN KEY (foreign_k) REFERENCES table1(id)
)
