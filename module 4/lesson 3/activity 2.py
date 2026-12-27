mia = {"Ava", "Ben", "Leo", "Zoe", "Raj"}
leo = {"Ben", "Mia", "Zoe", "Kai", "Tom"}

print("Mutual friends:", sorted(mia & leo))
print("Everyone together:", sorted(mia | leo))
print("Only Mia's friends:", sorted(mia - leo))
print("Friends of just one:", sorted(mia ^ leo))

name = input("\nWho are you looking for? ")
if name in mia and name in leo:
    print(name, "is friends with both!")
elif name in mia:
    print(name, "is Mia's friend.")
elif name in leo:
    print(name, "is Leo's friend.")
else:
    print("Nobody knows", name ,"yet.")

suggestions = leo - mia - {"Mia"}
print("\nFriend suggestions for Mia:", sorted(suggestions))

