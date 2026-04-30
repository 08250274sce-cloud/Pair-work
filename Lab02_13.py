# Step 1: Ask for student IDs
id1 = int(input("Enter first student ID: "))
id2 = int(input("Enter second student ID: "))
last_two_1 = id1% 100   # last two digits
last_two_2 = id2 % 100   # last two digits
unique_value = (last_two_1 + last_two_2) % 10
print("Unique Value generated:", unique_value)
# Step 2: Collect student names
students = []
while True:
    name = input("Enter student name (or type 'exit' to finish): ").strip()
    if name.lower() == "exit":
        break
    if name == "":
        print(" Warning: Blank name entered, skipping...")
        continue
    students.append(name)
# <<<<<<< Updated upstream
# =======
# Step 3: Show student names
print("\n--- Student List ---")
for s in students:
    print(s)
# >>>>>>> Stashed changes
# <<<<<<< Updated upstream
# =======
    # Step 4: Quiz for each student
for s in students:
    print("\nNow conducting quiz for:", s)
    score = 0
# >>>>>>> Stashed changes
# <<<<<<< Updated upstream
# =======
# Question 1
    q1 = int(input(f"Q1: What is {unique_value} + 2? "))
    if q1 == unique_value + 2:
        score += 1

    # Question 2
    q2 = int(input(f"Q2: What is {unique_value} × 3? "))
    if q2 == unique_value * 3:
        score += 1

    # Question 3
    q3 = int(input(f"Q3: What is {unique_value} + 5? "))
    if q3 == unique_value + 5:
        score += 1

    # Step 5: Performance check
    if score == 0 or s.strip() == "":
        print("⚠️ Warning: Score is 0 or name is empty, skipping processing...")
        continue

    print(s, "scored:", score)

    # Performance level
    if score == 3:
        print("Performance Level: Excellent")
    elif score == 2:
        print("Performance Level: Good")
    elif score == 1:
        print("Performance Level: Needs Improvement")
    else:
        print("Performance Level: Poor")

    # Certificate eligibility
    if score >= 2:
        print("Eligible for Certificate")
    else:
        print(" Not Eligible for Certificate")
# >>>>>>> Stashed changes
# =======
 # Step 6: Print stars pattern
    print("\n--- Performance Stars ---")
    if score > 0:
        for i in range(1, score + 1):
            print("* " * i)
    else:
        print("(No stars)")
# >>>>>>> Stashed changes
