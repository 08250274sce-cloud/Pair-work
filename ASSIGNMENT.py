last_two_1 = id1 % 100   # last two digits
last_two_2 = id2 % 100   # last two digits
unique_value = (last_two_1 + last_two_2) % 10
print("Unique Value generated:", unique_value)
<<<<<<< Updated upstream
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
<<<<<<< Updated upstream
=======
# Step 3: Show student names
print("\n--- Student List ---")
for s in students:
    print(s)
>>>>>>> Stashed changes
=======
    # Step 4: Quiz for each student
for s in students:
    print("\nNow conducting quiz for:", s)
    score = 0
>>>>>>> Stashed changes
