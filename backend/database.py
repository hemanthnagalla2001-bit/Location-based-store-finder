"""SQLite connection helpers."""

import sqlite3

from config import DATABASE_PATH


def get_connection():
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def row_to_dict(row):
    store = dict(row)
    services = store.get("services_available") or ""
    store["servicesAvailable"] = [s.strip() for s in services.split(",") if s.strip()]
    return {
        "id": store["id"],
        "storeName": store["store_name"],
        "category": store["category"],
        "address": store["address"],
        "city": store["city"],
        "province": store["province"],
        "postalCode": store["postal_code"],
        "latitude": store["latitude"],
        "longitude": store["longitude"],
        "phone": store["phone"],
        "website": store["website"],
        "rating": store["rating"],
        "openingHours": store["opening_hours"],
        "servicesAvailable": store["servicesAvailable"],
        "distanceKm": store.get("distance_km"),
    }
