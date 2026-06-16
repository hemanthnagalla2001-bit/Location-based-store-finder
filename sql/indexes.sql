-- Indexes supporting the most common store finder queries.

CREATE INDEX IF NOT EXISTS idx_stores_name ON stores (store_name);
CREATE INDEX IF NOT EXISTS idx_stores_category ON stores (category);
CREATE INDEX IF NOT EXISTS idx_stores_city ON stores (city);
CREATE INDEX IF NOT EXISTS idx_stores_latitude ON stores (latitude);
CREATE INDEX IF NOT EXISTS idx_stores_longitude ON stores (longitude);
CREATE INDEX IF NOT EXISTS idx_stores_rating ON stores (rating);

-- Composite index for the common category + city filter combination.
CREATE INDEX IF NOT EXISTS idx_stores_category_city ON stores (category, city);
