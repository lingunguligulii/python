drawn = [5, 12, 7, 5, 33, 12, 5, 21]
unique = set(drawn)

print("Numbers drawn:", len(drawn))
print("Different numbers:", len(unique))
for i in range(3):
    number = int(input("Add a number: "))
    unique.add(number)

print("Scored unique numbers:", sorted(unique))
print("Different numbers now:", len(unique))
print("Was 7 drawn", 7 in unique)
