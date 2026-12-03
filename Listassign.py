
# Get marks of 5 students
marks = []

for i in range(5):
    mark = int(input("Enter student mark: "))
    marks.append(mark)

# Display all marks
print("All marks:", marks)

# Add a new student's mark
marks.append(80)
print("After adding new mark:", marks)

# Insert a mark at the second position
marks.insert(1, 90)
print("After inserting mark:", marks)

# Remove a particular mark
marks.remove(80)
print("After removing mark:", marks)

# Display highest and lowest marks
print("Highest mark:", max(marks))
print("Lowest mark:", min(marks))

# Calculate total and average
total = sum(marks)
average = total / len(marks)

print("Total marks:", total)
print("Average marks:", average)

# Sort marks in ascending order
marks.sort()
print("Ascending order:", marks)

# Count students who scored above 75
count = len([mark for mark in marks if mark > 75])
print(count)

print("Students scored above 75:", count)

# Display marks greater than or equal to 50
print("Marks greater than or equal to 50:")

for mark in marks:
    if mark >= 50:
        print(mark)
