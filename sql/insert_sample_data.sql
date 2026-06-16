-- A handful of representative rows. The full 1,000+ record dataset is generated
-- by scripts/generate_store_data.py and loaded with scripts/import_to_database.py.

INSERT INTO stores (
    store_name, category, address, city, province, postal_code,
    latitude, longitude, phone, website, rating, opening_hours, services_available
) VALUES
('Maple Leaf Grocery', 'Grocery', '120 King Street', 'Toronto', 'ON', 'M5H 1J9',
 43.6510, -79.3470, '(416) 555-0148', 'mapleleafgrocery.ca', 4.3,
 'Mon-Sun 8:00 AM - 10:00 PM', 'Delivery, Pickup, Pharmacy Counter'),

('Shoppers Drug Mart', 'Pharmacy', '45 Queen Street West', 'Toronto', 'ON', 'M5H 2M9',
 43.6525, -79.3817, '(416) 555-0193', 'shoppersdrugmart.ca', 4.1,
 'Mon-Sun 9:00 AM - 9:00 PM', 'Prescription Refill, Vaccinations, Photo Printing'),

('Best Buy Electronics', 'Electronics', '220 Yonge Street', 'Toronto', 'ON', 'M5B 2H1',
 43.6555, -79.3806, '(416) 555-0212', 'bestbuy.ca', 4.0,
 'Mon-Sat 10:00 AM - 9:00 PM, Sun 11:00 AM - 6:00 PM', 'Repair Service, Curbside Pickup, Trade-in'),

('Tim Hortons', 'Coffee Shop', '310 Bloor Street West', 'Toronto', 'ON', 'M5S 1W4',
 43.6677, -79.3998, '(416) 555-0334', 'timhortons.ca', 4.2,
 'Mon-Sun 6:00 AM - 9:00 PM', 'Drive-Thru, Mobile Order, Catering'),

('GoodLife Fitness', 'Fitness', '88 Front Street East', 'Toronto', 'ON', 'M5E 1B5',
 43.6478, -79.3737, '(416) 555-0421', 'goodlifefitness.com', 4.4,
 'Mon-Fri 5:00 AM - 11:00 PM, Sat-Sun 7:00 AM - 8:00 PM', 'Personal Training, Group Classes, Sauna');
