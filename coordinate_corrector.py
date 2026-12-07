
from global_land_mask import globe
import math


OFFSHORE_DISTANCE = 18
EARTH_RADIUS = 6371.0


def check_coordinates(latitude, longitude):
    """
    Classify coordinates using the global land mask.

    Returns:
        'land'  - classified as land
        'water' - classified as water
        'unknown' - check failed
    """

    try:
        result = globe.is_land(latitude, longitude)

        if bool(result):
            return "land"
        else:
            return "water"

    except Exception as error:
        print("Land/sea check failed:", error)
        return "unknown"


def move_offshore(latitude, longitude, direction,
                  distance_km=OFFSHORE_DISTANCE):
    """
    Move coordinates a specified distance in a cardinal direction.
    """

    directions = {
        "N": 0,
        "E": 90,
        "S": 180,
        "W": 270
    }

    if direction not in directions:
        raise ValueError("Direction must be N, S, E or W.")

    lat1 = math.radians(latitude)
    lon1 = math.radians(longitude)

    angular_distance = distance_km / EARTH_RADIUS
    bearing = math.radians(directions[direction])

    lat2 = math.asin(
        math.sin(lat1) * math.cos(angular_distance)
        + math.cos(lat1) * math.sin(angular_distance)
        * math.cos(bearing)
    )

    lon2 = lon1 + math.atan2(
        math.sin(bearing) * math.sin(angular_distance)
        * math.cos(lat1),
        math.cos(angular_distance)
        - math.sin(lat1) * math.sin(lat2)
    )

    new_latitude = math.degrees(lat2)
    new_longitude = math.degrees(lon2)

    new_longitude = (new_longitude + 180) % 360 - 180

    return new_latitude, new_longitude


def get_sea_coordinates(latitude, longitude, direction):
    """
    Check the original coordinates.
    If they are on land, move 18 km offshore.
    Verify the adjusted coordinates before returning them.
    """

    print("\nChecking original coordinates...")

    status = check_coordinates(latitude, longitude)

    if status == "unknown":
        print("Could not establish whether the original point is at sea.")
        return None

    if status == "water":
        print("Original coordinates are classified as WATER.")

        return {
            "latitude": latitude,
            "longitude": longitude,
            "adjusted": False
        }

    print("Original coordinates are classified as LAND.")

    print(
        "\nMoving",
        OFFSHORE_DISTANCE,
        "km towards the",
        direction
    )

    new_latitude, new_longitude = move_offshore(
        latitude,
        longitude,
        direction
    )

    print("\nAdjusted coordinates:")
    print("Latitude:", round(new_latitude, 7))
    print("Longitude:", round(new_longitude, 7))

    print("\nChecking adjusted coordinates...")

    new_status = check_coordinates(
        new_latitude,
        new_longitude
    )

    if new_status != "water":
        print("Could not confirm that the adjusted point is at sea.")
        return None

    print("Adjusted coordinates are classified as WATER.")

    return {
        "latitude": new_latitude,
        "longitude": new_longitude,
        "adjusted": True
    }


def force_offshore(latitude, longitude, direction):
    """
    Force an additional 18 km movement in the chosen direction.
    Does not require the original point to be classified as land.
    """

    new_latitude, new_longitude = move_offshore(
        latitude,
        longitude,
        direction,
        OFFSHORE_DISTANCE
    )

    print("\nFORCED OFFSHORE ADJUSTMENT")
    print("----------------------")
    print("Previous latitude:", latitude)
    print("Previous longitude:", longitude)
    print("New latitude:", round(new_latitude, 7))
    print("New longitude:", round(new_longitude, 7))

    status = check_coordinates(new_latitude, new_longitude)

    if status != "water":
        print("\nWARNING: New point could not be confirmed as water.")
        return None

    print("New point classified as WATER.")

    return {
        "latitude": new_latitude,
        "longitude": new_longitude,
        "adjusted": True
    }
