
# OFFSHORE WIND DEPTH ESTIMATOR
# MODULE 1: GEOGRAPHICAL LOOKUP

import urllib.request
import urllib.parse
import json


def get_longitude(province, reference):

    # 1. BUILD SEARCH QUERY

    search_query = reference + ", " + province + ", Spain"

    parameters = urllib.parse.urlencode({
        "q": search_query,
        "format": "jsonv2",
        "limit": 3
    })

    url = "https://nominatim.openstreetmap.org/search?" + parameters

    # 2. CONTACT OPENSTREETMAP

    request = urllib.request.Request(
        url,
        headers={
            "User-Agent": "OceanWindsDepthEstimator/1.0 (research project)"
        }
    )

    print("\nSearching for:", search_query)

    try:
        response = urllib.request.urlopen(request, timeout=20)
        data = json.loads(response.read().decode("utf-8"))

    except Exception as error:
        print("Geographical lookup failed:", error)
        return None

    # 3. CHECK RESULTS

    if len(data) == 0:
        print("No geographical results found.")
        return None

    print("\nSEARCH RESULTS")
    print("----------------------")

    for i, place in enumerate(data):

        print("\nResult:", i + 1)
        print("Name:", place["display_name"])
        print("Latitude:", place["lat"])
        print("Longitude:", place["lon"])

    # 4. SELECT CORRECT RESULT

    if len(data) == 1:
        selected = data[0]

    else:
        choice = input("\nSelect the correct result (1-" + str(len(data)) + "): ")

        try:
            selected = data[int(choice) - 1]

        except (ValueError, IndexError):
            print("Invalid selection.")
            return None

    # 5. RETURN LONGITUDE

    longitude = float(selected["lon"])

    print("\nSelected longitude:", longitude)

    return longitude


# PREVENT AUTOMATIC EXECUTION WHEN IMPORTED
if __name__ == "__main__":

    province = input("Enter province: ")
    reference = input("Enter nearest port or coastal reference: ")

    get_longitude(province, reference)
