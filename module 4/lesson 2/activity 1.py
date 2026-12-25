days = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")

print("First day:", days[0])
print("Last day:", days[-1])
print("Weekdays:", days[:5])
print("Weekend:", days[5:])
print("Days in a week:", len(days))
print("Is Funday a day?:", "Funday" in days)

for number, day in enumerate(days, start=1):
    print(number, day)

try:
    days[0] = "Funday"
except TypeError:
    print("Nice Try! Tuples cannot be chanegd")