def get_float_input(msg):
    while True:
        try:
            return float(input(msg))
        except ValueError:
            print("Invalid number. Try again.")
