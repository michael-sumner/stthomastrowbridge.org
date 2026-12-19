#!/usr/bin/env python3
"""Generate the achurchnearyou.com venue-search grid over England.

Tiles England into cells whose search radius is 10 miles (the radius used by the
achurchnearyou "find a church" search), so neighbouring searches overlap and no
venue falls between cells. Only cells whose centre lies inside the England
boundary are emitted; the boundary file is a simplified ONS snapshot kept next
to this script.

Output: one JSON object per line with lat/lon/url, plus a summary on stderr.
"""

from __future__ import annotations

import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BOUNDARY = os.path.join(HERE, "england_boundary.json")

# 10 statute miles, converted to the degrees-per-unit the API expects.
RADIUS_MILES = 10.0
METRES_PER_MILE = 1609.344
METRES_PER_DEGREE_LAT = 111_132.0  # mean; good enough for cell sizing

LON_MIN, LON_MAX = -6.50, 1.90
LAT_MIN, LAT_MAX = 49.80, 55.90

API = (
    "https://www.achurchnearyou.com/api/internal/venues/venue/"
    "?name=&filter_geo_lat={lat:.6f}&filter_geo_lon={lon:.6f}"
    "&filter_geo_radius={radius}&postcode=&ordering=filter_geo_distance"
    "&limit=500"
)


def load_boundary(path: str) -> list:
    with open(path, encoding="utf-8") as fh:
        doc = json.load(fh)
    return doc["features"][0]["geometry"]["coordinates"]


def point_in_ring(x: float, y: float, ring: list) -> bool:
    """Ray-cast test. ring is a list of [lon, lat] pairs, implicitly closed."""
    inside = False
    j = len(ring) - 1
    for i in range(len(ring)):
        xi, yi = ring[i]
        xj, yj = ring[j]
        if (yi > y) != (yj > y):
            crossing = (xj - xi) * (y - yi) / (yj - yi) + xi
            if x < crossing:
                inside = not inside
        j = i
    return inside


def point_in_polygon(x: float, y: float, polygon: list) -> bool:
    outer, holes = polygon[0], polygon[1:]
    if not point_in_ring(x, y, outer):
        return False
    return not any(point_in_ring(x, y, hole) for hole in holes)


def in_england(x: float, y: float, polygons: list) -> bool:
    return any(point_in_polygon(x, y, poly) for poly in polygons)


def main() -> int:
    polygons = load_boundary(BOUNDARY)

    # Cell spacing equals the search diameter so adjacent circles tile the plane
    # without gaps; longitude spacing widens with latitude.
    step_lat = (RADIUS_MILES * METRES_PER_MILE) / METRES_PER_DEGREE_LAT
    mid_lat = math.radians((LAT_MIN + LAT_MAX) / 2.0)
    step_lon = step_lat / math.cos(mid_lat)

    tiles = []
    lat = LAT_MIN
    row = 0
    while lat <= LAT_MAX:
        lon = LON_MIN
        col = 0
        while lon <= LON_MAX:
            if in_england(lon, lat, polygons):
                tiles.append(
                    {
                        "row": row,
                        "col": col,
                        "lat": round(lat, 6),
                        "lon": round(lon, 6),
                        "url": API.format(lat=lat, lon=lon, radius=RADIUS_MILES),
                    }
                )
            lon += step_lon
            col += 1
        lat += step_lat
        row += 1

    for tile in tiles:
        print(json.dumps(tile))
    print(
        f"grid: {len(tiles)} cells, step_lat={step_lat:.6f} step_lon={step_lon:.6f}",
        file=sys.stderr,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())