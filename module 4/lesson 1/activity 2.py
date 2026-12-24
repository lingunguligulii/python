inventory = ["sword", "Sheild", "Potion", "Map"]
print("Inventory:", inventory)
print("Hotbar(first 3):", inventory[:3])

found = input("What did you find? ")
if found in inventory:
    print("You already have a", found)
else:
    inventory.append(found)
    print(found, "added! You now have", len(inventory), "items.")

use = input("Which item do you want to use? ")
if use in inventory:
    inventory.remove(use)
    print("You used the", use)
else:
    print("You don't have a", use)

slot = int(input("Slot number to swap (0 to " + str(len(inventory) - 1) + "): "))
if 0 <= slot < len(inventory):
    new_item = input("New item: ")
    old_item = inventory[slot]
    inventory[slot] = new_item
    print("Swapped", old_item, "for", new_item)
else:
    print("That slot does not exist!")

inventory.sort()
print("\n==== PLAYER INVENTORY =====")
for slot, item in enumerate(inventory):
    print("Slot", slot, "->", item)
