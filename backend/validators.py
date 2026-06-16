"""Request input validation helpers."""

from config import VALID_CATEGORIES, MAX_NEARBY_RADIUS_KM
from geo_utils import is_valid_latitude, is_valid_longitude


class ValidationError(Exception):
    def __init__(self, message):
        super().__init__(message)
        self.message = message


def parse_float(value, field_name):
    try:
        return float(value)
    except (TypeError, ValueError):
        raise ValidationError(f"'{field_name}' must be a number")


def parse_int(value, field_name, default=None):
    if value is None:
        return default
    try:
        return int(value)
    except (TypeError, ValueError):
        raise ValidationError(f"'{field_name}' must be an integer")


def validate_category(category):
    if category and category not in VALID_CATEGORIES:
        raise ValidationError(
            f"'{category}' is not a recognised category. "
            f"Valid options: {', '.join(VALID_CATEGORIES)}"
        )
    return category


def validate_rating(rating):
    if rating is None:
        return None
    value = parse_float(rating, "rating")
    if not 0 <= value <= 5:
        raise ValidationError("'rating' must be between 0 and 5")
    return value


def validate_coordinates(lat, lng):
    latitude = parse_float(lat, "lat")
    longitude = parse_float(lng, "lng")
    if not is_valid_latitude(latitude):
        raise ValidationError("'lat' must be between -90 and 90")
    if not is_valid_longitude(longitude):
        raise ValidationError("'lng' must be between -180 and 180")
    return latitude, longitude


def validate_radius(radius):
    if radius is None:
        return None
    value = parse_float(radius, "radius")
    if value <= 0 or value > MAX_NEARBY_RADIUS_KM:
        raise ValidationError(f"'radius' must be between 0 and {MAX_NEARBY_RADIUS_KM} km")
    return value
