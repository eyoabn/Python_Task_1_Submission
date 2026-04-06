# Helper functions for the math logic
def addition(a, b):
    return a + b

def subtraction(a, b):
    return a - b

def multiplication(a, b):
    return a * b

def division(a, b):
    # Prevent the program from crashing if dividing by zero
    if b == 0:
        return "Math Error: Division by zero is not allowed."
    return a / b

def run_calc_program():
    """Runs an interactive calculator in the terminal."""
    print("========== TERMINAL CALCULATOR ==========")
    print("[1] Addition")
    print("[2] Subtraction")
    print("[3] Multiplication")
    print("[4] Division")
    print("[exit] Close the program")
    print("=========================================")

    while True:
        user_option = input("\nSelect an option (1/2/3/4 or 'exit'): ")

        if user_option.lower() == 'exit':
            print("Shutting down calculator...")
            break

        if user_option in ('1', '2', '3', '4'):
            # Try/except block ensures the app doesn't crash if they type letters instead of numbers
            try:
                val1 = float(input("Type the first number: "))
                val2 = float(input("Type the second number: "))
            except ValueError:
                print("Error: Please type numbers only!")
                continue

            # Process the calculation based on user input
            if user_option == '1':
                print(f"Answer: {val1} + {val2} = {addition(val1, val2)}")
            elif user_option == '2':
                print(f"Answer: {val1} - {val2} = {subtraction(val1, val2)}")
            elif user_option == '3':
                print(f"Answer: {val1} * {val2} = {multiplication(val1, val2)}")
            elif user_option == '4':
                print(f"Answer: {val1} / {val2} = {division(val1, val2)}")
        else:
            print("Unrecognized command. Please choose a number from the menu.")

if __name__ == "__main__":
    run_calc_program()
