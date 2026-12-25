mains = (("Burger", 6.5), ("Pizza", 8.0), ("Juice", 2.5))
desserts = (("Cake", 3.0), ("Ice Cream", 2.0))
menu = mains + desserts

print("=" * 26)
print("  CODZY CAFE MENU")
print("=" * 26)
for number, (dish, price) in enumerate(menu, start=1):
    print(f"{number}. {dish:<12}{price:.2f}")

order = []
while True:
    choice = input("Dish number (or done): ")
    if choice == "done":
        break
    if choice.isdigit() and 1<= int(choice) <= len(menu):
        order.append(menu[int(choice) - 1])
        print("Added", menu[int(choice) - 1][0])
    else:
        print("Please type a menu number.")

print("\n----- YOUR BILL -----")
total = 0
for dish, price in order:
    print(f"{dish:<12}{price:.2f}")
    total += price
print(f"{'TOTAL':<12}{total:.2f}")