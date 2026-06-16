-- Schema for the store finder database.

DROP TABLE IF EXISTS stores;

CREATE TABLE stores (
    id                  INTEGER PRIMARY KEY AUTOINCREMENT,
    store_name          TEXT NOT NULL,
    category            TEXT NOT NULL,
    address             TEXT NOT NULL,
    city                TEXT NOT NULL,
    province            TEXT NOT NULL,
    postal_code         TEXT,
    latitude            REAL NOT NULL,
    longitude           REAL NOT NULL,
    phone               TEXT,
    website             TEXT,
    rating              REAL CHECK (rating >= 0 AND rating <= 5),
    opening_hours       TEXT,
    services_available  TEXT
);
