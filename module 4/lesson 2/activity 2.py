students =(
    ("Amar", 12, "Computer science"),
    ("Sara", 13, "Maths"),
    ("Rafi", 12, "Science"),
    ("Nila", 14, "Art"),
)

print("===== STUDENT RECORDS =====")
for name, age, subject in students:
    print(name, "-", age, "-", subject)

count_12 = 0
for name, age, subject in students:
    if age == 12:
        count_12 += 1
print("\nStudents aged 12:", count_12)

oldest = students[0]
for record in students:
    if record[1] > oldest[1]:
        oldest = record
print("Oldest:", oldest[0], "(" + str(oldest[1]) + ")")

search = input("\nSearch for a student: ")
found = False
for name, age, subject in students:
    if name.lower()== search.lower():
        print(name, "is", age, "and loves", subject)
        found = True
if not found:
    print("No student called", search)