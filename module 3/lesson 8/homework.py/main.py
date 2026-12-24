from manager_module import (
    generate_id,
    calculate_price,
    calculate_delivery_date,
    format_event_date
)


def booking_feature():
    print("\n--- Event Booking ---")
    customer = input("Enter customer name: ").strip()
    event_name = input("Enter event name: ").strip()

    try:
        year = int(input("Enter event year (e.g. 2027): "))
        month = int(input("Enter event month (1-12): "))
        day = int(input("Enter event day: "))
        event_date = format_event_date(year, month, day)

        today = format_event_date(
            __import__("datetime").date.today().year,
            __import__("datetime").date.today().month,
            __import__("datetime").date.today().day
        )

        booking_id = generate_id("EVT")
        days_left = (event_date - today).days

        print("\nBooking created!")
        print(f"Customer: {customer}")
        print(f"Event: {event_name}")
        print(f"Booking ID: {booking_id}")
        print(f"Event date: {event_date.strftime('%d %B %Y')}")

        if days_left > 0:
            print(f"{event_name} is in {days_left} days!")
        elif days_left == 0:
            print(f"{event_name} is today!")
        else:
            print(f"{event_name} was {-days_left} days ago.")

    except ValueError:
        print("Invalid date. Please enter a real date and valid numbers.")


def delivery_feature():
    print("\n--- Delivery Planner ---")
    try:
        days = int(input("How many days from today until delivery? "))
        delivery_date = calculate_delivery_date(days)
        order_id = generate_id("ORD")

        print("\nDelivery planned!")
        print(f"Order ID: {order_id}")
        print(f"Delivery date: {delivery_date.strftime('%d %B %Y')}")
    except ValueError as error:
        print(f"Invalid input: {error}")


def price_feature():
    print("\n--- Price Calculator ---")
    try:
        price = float(input("Enter price per item: $"))
        quantity = int(input("Enter quantity: "))
        discount = float(input("Enter discount percentage (0 if none): "))
        tax = float(input("Enter tax percentage (0 if none): "))

        if price < 0 or quantity < 0 or not (0 <= discount <= 100) or tax < 0:
            print("Please enter valid non-negative values and a discount from 0 to 100.")
            return

        subtotal, discount_amount, tax_amount, total = calculate_price(
            price, quantity, discount, tax
        )

        print("\nPrice summary")
        print(f"Subtotal: ${subtotal:.2f}")
        print(f"Discount: -${discount_amount:.2f}")
        print(f"Tax: ${tax_amount:.2f}")
        print(f"Final total: ${total:.2f}")

    except ValueError:
        print("Please enter numbers only.")


def main():
    while True:
        print("\n===== STUDENT BUSINESS TOOLKIT =====")
        print("1. Create an event booking")
        print("2. Plan a delivery")
        print("3. Calculate an order price")
        print("4. Exit")

        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            booking_feature()
        elif choice == "2":
            delivery_feature()
        elif choice == "3":
            price_feature()
        elif choice == "4":
            print("Thank you for using the toolkit!")
            break
        else:
            print("Invalid choice. Please choose 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
