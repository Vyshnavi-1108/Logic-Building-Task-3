# Employee Performance Bonus Eligibility
# employee performance scores
employees = {
    "Ravi": 92,
    "Anita": 88,
    "Kiran": 92,
    "Suresh": 85
}
# highest performance score initially 0
highest_score = 0
# loop for score in employee value
for score in employees.values():
    if score > highest_score: # for checking highest score
        highest_score = score
# find all employees with the highest score
top_performers = []
for name, score in employees.items():
    if score == highest_score:
        top_performers.append(name)
print(
    "Top Performers Eligible for Bonus:",
    ", ".join(top_performers),
    "(Score:", highest_score, ")"
)
