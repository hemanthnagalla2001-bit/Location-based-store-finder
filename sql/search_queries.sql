-- Example queries used by (or equivalent to) the backend API endpoints.

-- Search stores by name (partial match)
SELECT * FROM stores
WHERE store_name LIKE '%coffee%'
ORDER BY store_name;

-- Filter by category
SELECT * FROM stores
WHERE category = 'Pharmacy'
ORDER BY rating DESC;

-- Filter by city
SELECT * FROM stores
WHERE city = 'Toronto'
ORDER BY store_name;

-- Filter by minimum rating
SELECT * FROM stores
WHERE rating >= 4.0
ORDER BY rating DESC;

-- Combined category + city + rating filter
SELECT * FROM stores
WHERE category = 'Grocery'
  AND city = 'Vancouver'
  AND rating >= 4.0
ORDER BY rating DESC;

-- Nearby stores: cheap bounding-box pre-filter around a point
-- (43.6532, -79.3832) before the application applies the precise
-- Haversine distance calculation and sorts the results.
SELECT * FROM stores
WHERE latitude BETWEEN 43.6532 - (10.0 / 111.0) AND 43.6532 + (10.0 / 111.0)
  AND longitude BETWEEN -79.3832 - (10.0 / (111.0 * 0.72)) AND -79.3832 + (10.0 / (111.0 * 0.72));

-- Exact Haversine distance in SQL (requires the SQLite math extension that
-- exposes sin/cos/atan2/radians; the backend instead computes this in Python
-- for portability across SQLite builds).
SELECT
    id,
    store_name,
    (
        6371 * acos(
            cos(radians(43.6532)) * cos(radians(latitude)) *
            cos(radians(longitude) - radians(-79.3832)) +
            sin(radians(43.6532)) * sin(radians(latitude))
        )
    ) AS distance_km
FROM stores
ORDER BY distance_km
LIMIT 20;
