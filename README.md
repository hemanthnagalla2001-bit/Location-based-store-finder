# Location-Based Store Finder Application

A full-stack geospatial web application for discovering nearby stores. Users
can search by name, filter by category/city/rating, browse stores on an
interactive Leaflet map, and find the closest stores to their current
location using browser geolocation and a Haversine-based distance search.

## Overview

The project ships with a generated dataset of 1,200+ sample stores spread
across major Canadian cities, a Flask REST API backed by SQLite, and a
vanilla JavaScript/Leaflet frontend. It also includes QGIS-ready exports and
documentation for anyone who wants to explore the data in a desktop GIS tool.

## Features

- Interactive map with OpenStreetMap tiles and marker clustering
- Search stores by name
- Filter by category, city, and minimum rating
- "Locate Me" button using the browser Geolocation API
- Nearby store search with a configurable distance radius
- Distance-from-user shown in results once location is available
- Store detail panel and map popups with address, hours, and services
- Clicking a result focuses the corresponding marker on the map
- SQL schema with indexes tuned for the app's query patterns
- QGIS-compatible GeoJSON/CSV exports with an import and styling guide

## Tech Stack

| Layer       | Technology                          |
|-------------|--------------------------------------|
| Frontend    | HTML, CSS, JavaScript, Leaflet.js     |
| Backend     | Python, Flask                         |
| Database    | SQLite                                |
| Geospatial  | GeoJSON, QGIS                         |
| Data tools  | Python scripts, SQL                   |

## Folder Structure

```
location-based-store-finder/
  backend/        Flask API, database access, validation, Haversine logic
  frontend/       HTML/CSS/JS client using Leaflet.js
  data/           Generated stores.csv, stores.db, stores.geojson
  qgis/           QGIS-ready exports and usage guides
  sql/            Schema, sample inserts, indexes, example queries
  scripts/        Data generation, import, export, and validation scripts
  README.md
  requirements.txt
  .gitignore
```

## Setup Instructions

### Prerequisites

- Python 3.10+
- A modern web browser
- (Optional) QGIS, if you want to explore the geospatial exports

### 1. Install backend dependencies

```bash
pip install -r requirements.txt
```

### 2. Generate the sample dataset

```bash
python scripts/generate_store_data.py
```

This writes `data/stores.csv` with 1,200 sample store records.

### 3. Load the data into SQLite

```bash
python scripts/import_to_database.py
```

This creates `data/stores.db`, applies the schema from `sql/create_tables.sql`,
loads the CSV records, and builds the indexes from `sql/indexes.sql`.

### 4. Export GeoJSON and QGIS-ready files

```bash
python scripts/export_geojson.py
```

This writes `data/stores.geojson` and copies of `stores.geojson`/`stores.csv`
into the `qgis/` folder.

### 5. (Optional) Validate the data

```bash
python scripts/validate_locations.py
```

Reports any records with missing fields, out-of-range coordinates, invalid
categories, or out-of-range ratings.

## Backend Setup

Run the API server from the `backend/` folder:

```bash
cd backend
python app.py
```

The API starts on `http://127.0.0.1:5000`.

## Frontend Setup

The frontend is static and can be served with any local web server, for
example:

```bash
cd frontend
python -m http.server 8000
```

Then open `http://127.0.0.1:8000` in a browser. The frontend expects the
backend API to be running at `http://127.0.0.1:5000` (configurable via
`API_BASE_URL` in `frontend/js/api.js`).

## SQL Setup

The `sql/` folder documents the schema independently of the Python import
pipeline, useful for reviewing or running directly in a SQLite client:

```bash
sqlite3 data/stores.db < sql/create_tables.sql
sqlite3 data/stores.db < sql/indexes.sql
sqlite3 data/stores.db < sql/insert_sample_data.sql
```

`sql/search_queries.sql` contains example search, filter, and nearby-store
queries that mirror the backend API's behavior.

## QGIS Usage Guide

See [`qgis/qgis-import-guide.md`](qgis/qgis-import-guide.md) for importing
`stores.geojson`/`stores.csv`, styling points by category, building a
heatmap, and filtering by category or city.

See [`qgis/sample-map-layout.md`](qgis/sample-map-layout.md) for composing
and exporting a print-ready map layout.

## API Endpoints

| Method | Endpoint                                    | Description                              |
|--------|----------------------------------------------|-------------------------------------------|
| GET    | `/api/stores`                                 | List all stores (paginated)               |
| GET    | `/api/stores/search?query=walmart`            | Search stores by name                     |
| GET    | `/api/stores/filter?category=&city=&rating=`  | Filter by category, city, and/or rating   |
| GET    | `/api/stores/nearby?lat=&lng=&radius=`        | Find nearby stores within a radius (km)   |
| GET    | `/api/stores/{id}`                            | Get a single store by id                  |
| GET    | `/api/health`                                 | Health check                              |

All endpoints return JSON and respond with a `400` status and an `error`
message when input validation fails (e.g. an invalid category, an
out-of-range latitude, or a malformed number).

## Data Model

Each store record contains:

- `id` - unique identifier
- `storeName` - display name
- `category` - one of the ten supported categories
- `address`, `city`, `province`, `postalCode` - location details
- `latitude`, `longitude` - WGS84 coordinates
- `phone`, `website` - contact details
- `rating` - 0-5 scale
- `openingHours` - human-readable hours string
- `servicesAvailable` - list of services offered at that location

Supported categories: Grocery, Pharmacy, Electronics, Clothing, Restaurant,
Coffee Shop, Hardware, Fitness, Bookstore, Department Store.

## Nearby Store Search Logic

1. The user clicks **Locate Me** in the browser.
2. The browser's Geolocation API returns the user's latitude/longitude.
3. The frontend calls `GET /api/stores/nearby` with those coordinates and a
   radius selected from the UI.
4. The backend first narrows candidates with a cheap latitude/longitude
   bounding-box query (using the indexed columns), then computes the exact
   Haversine distance for each candidate.
5. Stores outside the requested radius are discarded; the rest are sorted by
   distance, ascending.
6. The frontend renders the sorted results in the list and on the map, and
   displays the distance for each store.

## Haversine Distance Explanation

The Haversine formula computes the great-circle distance between two points
on a sphere given their latitude and longitude, which is a good
approximation of distance on Earth's surface for this use case:

```
a = sin²(Δφ/2) + cos(φ1) · cos(φ2) · sin²(Δλ/2)
c = 2 · atan2(√a, √(1−a))
distance = R · c
```

where `φ` is latitude, `λ` is longitude (in radians), and `R` is Earth's
radius (~6,371 km). This is implemented in
[`backend/geo_utils.py`](backend/geo_utils.py).

## Performance Optimization Notes

- Indexes exist on `store_name`, `category`, `city`, `latitude`, `longitude`,
  and `rating` (see `sql/indexes.sql`), keeping search and filter queries
  efficient even as the dataset grows.
- The nearby-store endpoint applies a bounding-box pre-filter using the
  latitude/longitude indexes before running the more expensive Haversine
  calculation, so the trigonometric distance formula only runs against a
  small candidate set rather than the entire table.
- API responses are capped (`limit`/`MAX_PAGE_LIMIT`) to avoid returning
  unbounded result sets.
- The frontend uses marker clustering so the map stays responsive with
  1,000+ markers on screen at once.

## Screenshots

_Add screenshots of the map view, search/filter UI, and store detail panel
here once the app is running locally._

## Future Improvements

- Add user accounts and the ability to save favorite stores
- Add pagination controls to the frontend result list
- Support routing/directions to a selected store
- Add automated tests for the backend API
- Deploy the backend and frontend to a hosting provider
