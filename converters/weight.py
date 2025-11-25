from utils.helper import get_float_input

POUND_TO_KG = 0.453592


def kg_to_pound(kg):
    return kg / POUND_TO_KG


def pound_to_kg(lb):
    return lb * POUND_TO_KG


def weight_menu():
    print("\n--- Weight Conversion ---")
    print("1 → Kilogram to Pound (LB)")
    print("2 → Pound (LB) to Kilogram")

    choice = input("Enter: ")

    if choice == "1":
        value = get_float_input("Enter kg: ")
        print(f"{value} kg = {kg_to_pound(value)} lb")

    elif choice == "2":
        value = get_float_input("Enter lb: ")
        print(f"{value} lb = {pound_to_kg(value)} kg")

    else:
        print("Invalid option.")
