"""Application configuration and path constants."""

import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")
DATABASE_PATH = os.path.join(DATA_DIR, "stores.db")

DEFAULT_NEARBY_RADIUS_KM = 10
MAX_NEARBY_RADIUS_KM = 200
DEFAULT_PAGE_LIMIT = 200
MAX_PAGE_LIMIT = 1000

VALID_CATEGORIES = [
    "Grocery",
    "Pharmacy",
    "Electronics",
    "Clothing",
    "Restaurant",
    "Coffee Shop",
    "Hardware",
    "Fitness",
    "Bookstore",
    "Department Store",
]
