

from geoloc import get_longitude
from coordinate_corrector import (
    get_sea_coordinates,
    force_offshore
)
from depth_estimator import get_depth, display_depth


def run_project():

    print("\n====================================")
    print("     NEW PROJECT")
    print("====================================")

    try:
        latitude = float(input("\nEnter project latitude: "))
        province = input("Enter province: ").strip()
        reference = input("Enter nearest port or coastal reference: ").strip()

        direction = input(
            "In which direction is the sea? (N/S/E/W): "
        ).strip().upper()

        if not -90 <= latitude <= 90:
            raise ValueError("Invalid latitude.")

        if direction not in ["N", "S", "E", "W"]:
            raise ValueError("Direction must be N, S, E or W.")

    except ValueError as error:
        print("\nInvalid input:", error)
        return

    # Find longitude from the coastal reference

    longitude = get_longitude(province, reference)

    if longitude is None:
        print("Could not determine longitude.")
        return

    print("\nINITIAL PROJECT COORDINATES")
    print("Latitude:", latitude)
    print("Longitude:", longitude)

    # Check and correct initial coordinates

    coordinates = get_sea_coordinates(
        latitude,
        longitude,
        direction
    )

    if coordinates is None:
        print("\nNo verified offshore coordinate found.")
        return

    # Keep track of the current coordinates

    current_latitude = coordinates["latitude"]
    current_longitude = coordinates["longitude"]

    # Interactive result loop

    while True:

        data = get_depth(
            current_latitude,
            current_longitude
        )

        if data is None:
            print("\nNo bathymetry result available.")
        else:
            display_depth(data)

            print("\n====================================")
            print("PROJECT DEPTH ESTIMATE")
            print("====================================")

            print(
                "Estimated depth:",
                round(abs(float(data["avg"])), 2),
                "metres"
            )

            print("Coordinates:")
            print("Latitude:", current_latitude)
            print("Longitude:", current_longitude)
            print(f"Coordinates added: {current_latitude}, {current_longitude}")

        print("\n====================================")
        print("WHAT WOULD YOU LIKE TO DO?")
        print("====================================")

        print("1 - Accept result")
        print("2 - Force another 18 km offshore")
        print("3 - Start another project")
        print("4 - Exit")

        choice = input("\nSelect option: ").strip()

        if choice == "1":
            print("\nResult accepted.")
            return

        elif choice == "2":

            new_coordinates = force_offshore(
                current_latitude,
                current_longitude,
                direction
            )

            if new_coordinates is not None:

                current_latitude = new_coordinates["latitude"]
                current_longitude = new_coordinates["longitude"]

                print("\nNew coordinates selected.")
                print("Querying bathymetry again...")

            else:
                print("\nAdjustment unsuccessful.")
                print("Keeping the previous coordinates.")

        elif choice == "3":
            print("\nStarting another project...")
            return "new"

        elif choice == "4":
            print("\nClosing programme.")
            raise SystemExit

        else:
            print("\nInvalid selection. Please choose 1, 2, 3 or 4.")


# ==========================================
# MAIN PROGRAMME LOOP
# ==========================================

print("====================================")
print("     OFFSHORE WIND DEPTH ESTIMATOR")
print("====================================")

while True:

    result = run_project()

    if result != "new":
        print("\n====================================")
        print("PROGRAMME FINISHED")
        print("====================================")
        break

