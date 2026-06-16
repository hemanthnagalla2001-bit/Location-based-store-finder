"""API route definitions for the store finder backend."""

from math import cos, radians

from flask import Blueprint, jsonify, request

from database import get_connection, row_to_dict
from geo_utils import haversine_distance
from config import DEFAULT_NEARBY_RADIUS_KM, DEFAULT_PAGE_LIMIT, MAX_PAGE_LIMIT
from validators import (
    ValidationError,
    parse_int,
    validate_category,
    validate_coordinates,
    validate_radius,
    validate_rating,
)

api = Blueprint("api", __name__, url_prefix="/api")


@api.errorhandler(ValidationError)
def handle_validation_error(error):
    return jsonify({"error": error.message}), 400


@api.route("/stores", methods=["GET"])
def get_stores():
    limit = parse_int(request.args.get("limit"), "limit", default=DEFAULT_PAGE_LIMIT)
    offset = parse_int(request.args.get("offset"), "offset", default=0)
    limit = min(max(limit, 1), MAX_PAGE_LIMIT)
    offset = max(offset, 0)

    connection = get_connection()
    try:
        rows = connection.execute(
            "SELECT * FROM stores ORDER BY id LIMIT ? OFFSET ?", (limit, offset)
        ).fetchall()
        total = connection.execute("SELECT COUNT(*) AS count FROM stores").fetchone()["count"]
    finally:
        connection.close()

    return jsonify(
        {
            "total": total,
            "limit": limit,
            "offset": offset,
            "stores": [row_to_dict(row) for row in rows],
        }
    )


@api.route("/stores/search", methods=["GET"])
def search_stores():
    query = (request.args.get("query") or "").strip()
    if not query:
        raise ValidationError("'query' parameter is required")

    connection = get_connection()
    try:
        rows = connection.execute(
            "SELECT * FROM stores WHERE store_name LIKE ? ORDER BY store_name LIMIT ?",
            (f"%{query}%", MAX_PAGE_LIMIT),
        ).fetchall()
    finally:
        connection.close()

    return jsonify({"count": len(rows), "stores": [row_to_dict(row) for row in rows]})


@api.route("/stores/filter", methods=["GET"])
def filter_stores():
    category = validate_category(request.args.get("category"))
    city = request.args.get("city")
    min_rating = validate_rating(request.args.get("rating"))

    conditions = []
    params = []

    if category:
        conditions.append("category = ?")
        params.append(category)
    if city:
        conditions.append("city = ?")
        params.append(city)
    if min_rating is not None:
        conditions.append("rating >= ?")
        params.append(min_rating)

    where_clause = f"WHERE {' AND '.join(conditions)}" if conditions else ""
    sql = f"SELECT * FROM stores {where_clause} ORDER BY rating DESC LIMIT ?"
    params.append(MAX_PAGE_LIMIT)

    connection = get_connection()
    try:
        rows = connection.execute(sql, params).fetchall()
    finally:
        connection.close()

    return jsonify({"count": len(rows), "stores": [row_to_dict(row) for row in rows]})


@api.route("/stores/nearby", methods=["GET"])
def nearby_stores():
    lat, lng = validate_coordinates(request.args.get("lat"), request.args.get("lng"))
    radius = validate_radius(request.args.get("radius")) or DEFAULT_NEARBY_RADIUS_KM

    # Bounding box pre-filter keeps the haversine pass small on large tables.
    lat_delta = radius / 111.0
    lng_delta = radius / (111.0 * max(cos(radians(lat)), 0.01))

    connection = get_connection()
    try:
        rows = connection.execute(
            """
            SELECT * FROM stores
            WHERE latitude BETWEEN ? AND ?
              AND longitude BETWEEN ? AND ?
            """,
            (lat - lat_delta, lat + lat_delta, lng - lng_delta, lng + lng_delta),
        ).fetchall()
    finally:
        connection.close()

    results = []
    for row in rows:
        distance = haversine_distance(lat, lng, row["latitude"], row["longitude"])
        if distance <= radius:
            store = dict(row)
            store["distance_km"] = round(distance, 2)
            results.append(row_to_dict(store))

    results.sort(key=lambda store: store["distanceKm"])

    return jsonify({"count": len(results), "radiusKm": radius, "stores": results})


@api.route("/stores/<int:store_id>", methods=["GET"])
def get_store_by_id(store_id):
    connection = get_connection()
    try:
        row = connection.execute("SELECT * FROM stores WHERE id = ?", (store_id,)).fetchone()
    finally:
        connection.close()

    if row is None:
        return jsonify({"error": f"Store with id {store_id} was not found"}), 404

    return jsonify(row_to_dict(row))
