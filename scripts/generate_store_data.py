"""Generate a realistic sample dataset of store records as CSV.

Run from anywhere:
    python scripts/generate_store_data.py [count]
"""

import csv
import os
import random
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")
OUTPUT_PATH = os.path.join(DATA_DIR, "stores.csv")

DEFAULT_RECORD_COUNT = 1200

CITIES = [
    {"city": "Toronto", "province": "ON", "lat": 43.6532, "lng": -79.3832, "area_code": "416"},
    {"city": "Mississauga", "province": "ON", "lat": 43.5890, "lng": -79.6441, "area_code": "905"},
    {"city": "Ottawa", "province": "ON", "lat": 45.4215, "lng": -75.6972, "area_code": "613"},
    {"city": "Hamilton", "province": "ON", "lat": 43.2557, "lng": -79.8711, "area_code": "905"},
    {"city": "London", "province": "ON", "lat": 42.9849, "lng": -81.2453, "area_code": "519"},
    {"city": "Kitchener", "province": "ON", "lat": 43.4516, "lng": -80.4925, "area_code": "519"},
    {"city": "Montreal", "province": "QC", "lat": 45.5019, "lng": -73.5674, "area_code": "514"},
    {"city": "Quebec City", "province": "QC", "lat": 46.8139, "lng": -71.2080, "area_code": "418"},
    {"city": "Vancouver", "province": "BC", "lat": 49.2827, "lng": -123.1207, "area_code": "604"},
    {"city": "Victoria", "province": "BC", "lat": 48.4284, "lng": -123.3656, "area_code": "250"},
    {"city": "Surrey", "province": "BC", "lat": 49.1913, "lng": -122.8490, "area_code": "604"},
    {"city": "Calgary", "province": "AB", "lat": 51.0447, "lng": -114.0719, "area_code": "403"},
    {"city": "Edmonton", "province": "AB", "lat": 53.5461, "lng": -113.4938, "area_code": "780"},
    {"city": "Winnipeg", "province": "MB", "lat": 49.8951, "lng": -97.1384, "area_code": "204"},
    {"city": "Saskatoon", "province": "SK", "lat": 52.1332, "lng": -106.6700, "area_code": "306"},
    {"city": "Regina", "province": "SK", "lat": 50.4452, "lng": -104.6189, "area_code": "306"},
    {"city": "Halifax", "province": "NS", "lat": 44.6488, "lng": -63.5752, "area_code": "902"},
    {"city": "St. John's", "province": "NL", "lat": 47.5615, "lng": -52.7126, "area_code": "709"},
]

STREET_NAMES = [
    "King Street", "Queen Street", "Main Street", "Yonge Street", "Bloor Street",
    "Granville Street", "Robson Street", "Portage Avenue", "Jasper Avenue",
    "Spring Garden Road", "Water Street", "College Street", "Dundas Street",
    "Bank Street", "Rideau Street", "Sainte-Catherine Street", "Stephen Avenue",
    "Broadway Avenue", "Maple Avenue", "Elm Street", "Lakeshore Boulevard",
    "Riverside Drive", "Park Avenue", "Victoria Street", "Albert Street",
]

CATEGORY_BRANDS = {
    "Grocery": [
        "Loblaws", "Sobeys", "Metro", "No Frills", "FreshCo", "Real Canadian Superstore",
        "Maple Leaf Grocery", "Fresh Market", "Green Valley Grocers", "Harvest Foods",
    ],
    "Pharmacy": [
        "Shoppers Drug Mart", "Rexall", "Pharmasave", "Jean Coutu", "London Drugs",
        "Care Pharmacy", "Wellness Drug Mart", "MediPlus Pharmacy",
    ],
    "Electronics": [
        "Best Buy", "The Source", "Visions Electronics", "Memory Express",
        "CircuitWorld Electronics", "TechHub", "Gadget Galaxy",
    ],
    "Clothing": [
        "Old Navy", "Winners", "Mark's", "H&M", "Urban Threads", "Northern Apparel",
        "Style Avenue", "Cityscape Clothing",
    ],
    "Restaurant": [
        "The Keg", "Swiss Chalet", "Boston Pizza", "East Side Mario's", "Local Kitchen",
        "Harvest Table", "Northern Lights Diner", "The Garden Bistro",
    ],
    "Coffee Shop": [
        "Tim Hortons", "Starbucks", "Second Cup", "Coffee Time", "Bridgehead Coffee",
        "Roast & Co.", "Daily Grind", "Morning Brew",
    ],
    "Hardware": [
        "Home Hardware", "Canadian Tire", "Rona", "Home Depot", "Castle Building Centre",
        "ProBuild Hardware", "Tool & Trade",
    ],
    "Fitness": [
        "GoodLife Fitness", "Anytime Fitness", "Planet Fitness", "Movati Athletic",
        "Crunch Fitness", "Peak Performance Gym", "Iron Works Fitness",
    ],
    "Bookstore": [
        "Indigo", "Chapters", "Coles", "Book Nook", "Old Town Books",
        "Reader's Corner", "Paperback Exchange",
    ],
    "Department Store": [
        "The Bay", "Walmart", "Costco", "Giant Tiger", "Northern Department Store",
        "Value Plus", "Metro Mart",
    ],
}

SERVICES_BY_CATEGORY = {
    "Grocery": ["Delivery", "Pickup", "Pharmacy Counter", "Bakery", "Self-Checkout", "Floral Department"],
    "Pharmacy": ["Prescription Refill", "Vaccinations", "Photo Printing", "Home Delivery", "Health Consultation"],
    "Electronics": ["Repair Service", "Curbside Pickup", "Trade-in", "Extended Warranty", "Tech Support"],
    "Clothing": ["Alterations", "Curbside Pickup", "Gift Wrapping", "Loyalty Program"],
    "Restaurant": ["Dine-in", "Takeout", "Delivery", "Catering", "Reservations"],
    "Coffee Shop": ["Drive-Thru", "Mobile Order", "Catering", "Free Wi-Fi", "Outdoor Seating"],
    "Hardware": ["Tool Rental", "Curbside Pickup", "Delivery", "Key Cutting", "Paint Mixing"],
    "Fitness": ["Personal Training", "Group Classes", "Sauna", "Childcare", "Locker Rooms"],
    "Bookstore": ["Special Orders", "Author Events", "Gift Cards", "Reading Lounge"],
    "Department Store": ["Curbside Pickup", "Returns Counter", "Gift Registry", "Loyalty Program"],
}

OPENING_HOURS_TEMPLATES = [
    "Mon-Sun 8:00 AM - 10:00 PM",
    "Mon-Fri 9:00 AM - 9:00 PM, Sat-Sun 10:00 AM - 6:00 PM",
    "Mon-Sat 10:00 AM - 9:00 PM, Sun 11:00 AM - 6:00 PM",
    "Mon-Sun 6:00 AM - 9:00 PM",
    "Mon-Fri 5:00 AM - 11:00 PM, Sat-Sun 7:00 AM - 8:00 PM",
    "Mon-Sun 7:00 AM - 11:00 PM",
    "Mon-Sat 9:00 AM - 6:00 PM, Sun Closed",
]

CATEGORIES = list(CATEGORY_BRANDS.keys())
PROVINCE_POSTAL_LETTERS = "ABCEGHJKLMNPRSTVXY"


def random_postal_code(rng):
    letters = PROVINCE_POSTAL_LETTERS
    return (
        f"{rng.choice(letters)}{rng.randint(0, 9)}{rng.choice(letters)} "
        f"{rng.randint(0, 9)}{rng.choice(letters)}{rng.randint(0, 9)}"
    )


def random_phone(area_code, rng):
    return f"({area_code}) 555-{rng.randint(0, 9999):04d}"


def random_offset_coordinate(base_lat, base_lng, rng):
    # Roughly spreads stores within ~12km of the city center.
    lat_offset = rng.uniform(-0.11, 0.11)
    lng_offset = rng.uniform(-0.15, 0.15)
    return round(base_lat + lat_offset, 6), round(base_lng + lng_offset, 6)


def build_website(brand_name):
    slug = "".join(ch for ch in brand_name.lower() if ch.isalnum())
    return f"{slug}.ca"


def generate_store(store_id, rng):
    city_info = rng.choice(CITIES)
    category = rng.choice(CATEGORIES)
    brand = rng.choice(CATEGORY_BRANDS[category])
    street = rng.choice(STREET_NAMES)
    street_number = rng.randint(10, 9999)
    latitude, longitude = random_offset_coordinate(city_info["lat"], city_info["lng"], rng)
    services = rng.sample(
        SERVICES_BY_CATEGORY[category], k=rng.randint(2, min(4, len(SERVICES_BY_CATEGORY[category])))
    )

    return {
        "id": store_id,
        "storeName": f"{brand} - {city_info['city']}" if rng.random() < 0.3 else brand,
        "category": category,
        "address": f"{street_number} {street}",
        "city": city_info["city"],
        "province": city_info["province"],
        "postalCode": random_postal_code(rng),
        "latitude": latitude,
        "longitude": longitude,
        "phone": random_phone(city_info["area_code"], rng),
        "website": build_website(brand),
        "rating": round(rng.uniform(2.5, 5.0), 1),
        "openingHours": rng.choice(OPENING_HOURS_TEMPLATES),
        "servicesAvailable": ", ".join(services),
    }


def generate_dataset(count, seed=42):
    rng = random.Random(seed)
    return [generate_store(store_id, rng) for store_id in range(1, count + 1)]


def write_csv(stores, output_path):
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    fieldnames = [
        "id", "storeName", "category", "address", "city", "province", "postalCode",
        "latitude", "longitude", "phone", "website", "rating", "openingHours",
        "servicesAvailable",
    ]
    with open(output_path, "w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(stores)


def main():
    count = int(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_RECORD_COUNT
    stores = generate_dataset(count)
    write_csv(stores, OUTPUT_PATH)
    print(f"Generated {len(stores)} store records -> {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
