from utils.helper import get_float_input


def meter_to_km(m):
    return m / 1000


def km_to_meter(km):
    return km * 1000


def length_menu():
    print("\n--- Length Conversion ---")
    print("1 → Meter to Kilometer")
    print("2 → Kilometer to Meter")

    choice = input("Enter choice: ")

    if choice == "1":
        value = get_float_input("Enter meter value: ")
        print(f"{value} m = {meter_to_km(value)} km")

    elif choice == "2":
        value = get_float_input("Enter kilometer value: ")
        print(f"{value} km = {km_to_meter(value)} m")

    else:
        print("Invalid option.")
