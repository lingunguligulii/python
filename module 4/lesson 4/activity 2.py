from array import array

scores = array("i", [78, 85, 92, 67, 88])

new_score = int(input("Enter a new score (0-100): "))
if 0 <= new_score <= 100:
    scores.append(new_score)
    print("Score added.")
else:
    print("Invalid score, not added.")

total = 0
highest = scores[0]
for s in scores:
    total += s
    if s > highest:
        highest = s
average = total / len(scores)

above = 0
for s in scores:
    if s > average:
        above += 1

print("\n ===== SCORE REPORT =====")
print("Scores:", scores.tolist())
print("Total:", total, "(sum() says", str(sum(scores)) + ")")
print("Average:", round(average, 1))
print("Highest:", highest)
print("Above average:", above, "students")
print("Ranking:", sorted(scores, reverse=True))