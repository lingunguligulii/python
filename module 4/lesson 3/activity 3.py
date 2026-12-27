register = {"Amir", "Sara", "Lily", "Omar", "Ben", "Zoe"}
days = [
    {"Amir", "Sara", "Lily", "Omar", "Zoe"},     
    {"Amir", "Sara", "Omar", "Zoe", "Ben"},      
    {"Amir", "Sara", "Lily", "Zoe"},            
]
names = ["Monday", "Tuesday", "Wednesday"]

for name, present in zip(names, days):
    print(name, "-", len(present), "present")

every_day = register.copy()
at_least_once = set()
for present in days:
    every_day = every_day & present
    at_least_once = at_least_once | present

print("\nCame every day:", sorted(every_day))
print("Missed a day:", sorted(register - every_day))
print("Never came:", sorted(register - at_least_once))
print("Mystery names (not on register):", sorted(at_least_once - register))