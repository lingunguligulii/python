
from utility_module import calculate_percentage

import utility_module as utils


def main():
    while True:
        print("\n===== PYTHON UTILITY TOOLBOX =====")
        print("1. Calculate a percentage")
        print("2. Convert Celsius to Fahrenheit")
        print("3. Check a grade")
        print("4. Calculate the area of a rectangle")
        print("5. Exit")

        choice = input("Choose an option (1-5): ")

        try:
            if choice == "1":
                part = float(input("Enter the part: "))
                whole = float(input("Enter the whole: "))
                # Uses the function imported directly.
                result = calculate_percentage(part, whole)
                print(f"Percentage: {result:.2f}%")

            elif choice == "2":
                celsius = float(input("Enter temperature in Celsius: "))
                # Uses a function through the module alias.
                result = utils.celsius_to_fahrenheit(celsius)
                print(f"Temperature: {result:.1f} °F")

            elif choice == "3":
                mark = float(input("Enter your mark out of 100: "))
                result = utils.check_grade(mark)
                print(f"Your grade: {result}")

            elif choice == "4":
                length = float(input("Enter the rectangle's length: "))
                width = float(input("Enter the rectangle's width: "))
                result = utils.calculate_rectangle_area(length, width)
                print(f"Rectangle area: {result:.2f} square units")

            elif choice == "5":
                print("Thanks for using the toolbox. Goodbye!")
                break

            else:
                print("Invalid choice. Please choose a number from 1 to 5.")

        except ValueError as error:
            print(f"Input error: {error}")

if __name__ == "__main__":
    main()