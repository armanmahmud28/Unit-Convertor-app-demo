from converters.length import length_menu
from converters.weight import weight_menu
from converters.temperature import temperature_menu


def main():
    while True:
        print("\n--- Unit Converter ---")
        print("1 → Length Conversion")
        print("2 → Weight Conversion")
        print("3 → Temperature Conversion")
        print("0 → Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            length_menu()
        elif choice == "2":
            weight_menu()
        elif choice == "3":
            temperature_menu()
        elif choice == "0":
            print("Goodbye!")
            print("If you need come again.")
            break
        else:
            print("Invalid input. Try again.")


if __name__ == "__main__":
    main()
