print("===== SMART SHOPPING LIST =====")
shopping_list = ["Milk", "Bread", "Eggs", "Rice"]

print("Total items:", len(shopping_list))
print("First item:", shopping_list[0])
print("Last item:", shopping_list[-1])
print("First three:", shopping_list[:3])

shopping_list[0] = "Almond Milk"
shopping_list.append("Apples")
shopping_list.insert(0, "Chocolate")
shopping_list.remove("Eggs")
removed = shopping_list.pop()
print("Removed:", removed)

new_item = input("Enter an item to add: ")
shopping_list.append(new_item)
print(shopping_list)

shopping_list.sort()
print("\nFinal Shopping List:")
for number, item in enumerate(shopping_list, start=1):
    print(number, "-", item)
print("Items to buy:", len(shopping_list))