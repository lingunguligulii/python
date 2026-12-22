import random
import math

def generate_booking_id():
    return "CW" + str(random.randint(1000, 9999))

def get_ticket_price(ticket_type):
    if ticket_type == "student":
        return 20
    elif ticket_type == "student":
        return 30
    else:
        return 0

def calculate_service_fee(price):
    return math.ceil(price * 0.10)

def calculate_discount(price):
    if price >= 30:
        return price * 0.10
    return 0 

def calculate_final_price(price, fee, discount):
    return price + fee - discount

def display_booking(name, booking_id, price, fee, discount, total):
    print("\n---- BOOKING SUMMARY ----\n")
    print("Name:", name)
    print("Booking ID:", booking_id)
    print("Ticket Price: $" + str(price))
    print("Service Fee: $" + str(fee))
    print("Discount: $" + str(int(discount)))
    print("Final Price: $" + str(int(total)))
    print("\nBooking confirmed!")

print("==== CODING WORKSHOP BOOKING ====")
name = input("\nEnter your name: ")
ticket_type = input("Enter ticket type (student/regular): ").lower()

if ticket_type not in ["student", "regular"]:
    print("Invalid ticket type. Please choose student or regular.")
else:
    booking_id = generate_booking_id()
    price = get_ticket_price(ticket_type)
    fee = calculate_service_fee(price)
    discount = calculate_discount(price)
    total = calculate_final_price(price, fee, discount)

    display_booking(name, booking_id, price, fee, discount, total)
        
        

    