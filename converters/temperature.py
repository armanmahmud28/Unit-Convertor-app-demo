from utils.helper import get_float_input


def c_to_f(c):
    return (c * 9/5) + 32


def f_to_c(f):
    return (f - 32) * 5/9


def c_to_k(c):
    return c + 273.15


def k_to_c(k):
    return k - 273.15


def temperature_menu():
    print("\n--- Temperature Conversion ---")
    print("1 → Celsius to Fahrenheit")
    print("2 → Fahrenheit to Celsius")
    print("3 → Celsius to Kelvin")
    print("4 → Kelvin to Celsius")

    choice = input("Enter: ")

    if choice == "1":
        value = get_float_input("Enter °C: ")
        print(f"{value} °C = {c_to_f(value)} °F")

    elif choice == "2":
        value = get_float_input("Enter °F: ")
        print(f"{value} °F = {f_to_c(value)} °C")

    elif choice == "3":
        value = get_float_input("Enter °C: ")
        print(f"{value} °C = {c_to_k(value)} K")

    elif choice == "4":
        value = get_float_input("Enter K: ")
        print(f"{value} K = {k_to_c(value)} °C")

    else:
        print("Invalid option.")
