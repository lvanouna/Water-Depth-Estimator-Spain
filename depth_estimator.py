
import requests


def get_depth(latitude, longitude):
    """
    Query EMODnet Bathymetry at a single coordinate.
    Returns the raw API data, or None if the query fails.
    """

    url = "https://rest.emodnet-bathymetry.eu/depth_sample"

    params = {
        "geom": f"POINT({longitude} {latitude})"
    }

    print("\nContacting EMODnet...")

    try:
        response = requests.get(url, params=params, timeout=30)
        response.raise_for_status()
        data = response.json()

    except requests.RequestException as error:
        print("Could not contact EMODnet:", error)
        return None

    except ValueError:
        print("EMODnet returned an invalid response.")
        return None

    if "avg" not in data or data["avg"] is None:
        print("No average depth data available at this coordinate.")
        print("API response:", data)
        return None

    # Preserve the original signed values from EMODnet.
    data["latitude_queried"] = latitude
    data["longitude_queried"] = longitude

    return data


def display_depth(data):
    """Display the EMODnet result in a readable format."""

    print("\nBATHYMETRY RESULTS")
    print("----------------------")

    print("Latitude:", data["latitude_queried"])
    print("Longitude:", data["longitude_queried"])

    # EMODnet commonly represents underwater depth as a negative value.
    # Show the absolute magnitude as depth, but retain the raw value.
    average = float(data["avg"])
    print("Average depth:", round(abs(average), 2), "m",
          "(raw value:", average, ")")

    if data.get("smoothed") is not None:
        smoothed = float(data["smoothed"])
        print("Smoothed depth:", round(abs(smoothed), 2), "m",
              "(raw value:", smoothed, ")")

    if data.get("max") is not None:
        print("Maximum raw elevation:", data["max"], "m")

    if data.get("min") is not None:
        print("Minimum raw elevation:", data["min"], "m")

    reference = data.get("reference", {})
    if isinstance(reference, dict):
        print("Data source:", reference.get("identifier", "Unavailable"))
    else:
        print("Data source:", reference)




