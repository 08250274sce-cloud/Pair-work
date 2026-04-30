last_two_1 = id1 % 100   # last two digits
last_two_2 = id2 % 100   # last two digits
unique_value = (last_two_1 + last_two_2) % 10
print("Unique Value generated:", unique_value)