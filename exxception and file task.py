#1.
students = ["Arun", "Bala", "Chitra", "David", "Priya"]

try:
    index = int(input("Enter the index number (0-4): "))
    print("Student Name:", students[index])

except ValueError:
    print("Please enter a valid number!")

except IndexError:
    print("Invalid index! Please enter between 0 and 4.")



#2.
name = input("Enter student name: ")
age = input("Enter student age: ")
course = input("Enter student course: ")

# Writing data into file
file = open("student.txt", "w")

file.write("Student Name: " + name + "\n")
file.write("Student Age: " + age + "\n")
file.write("Student Course: " + course + "\n")

file.close()

# Reading data from file
file = open("student.txt", "r")

result = file.read()

print("\nStudent Details:")
print(result)

file.close()


#3.
# Writing 5 sentences
file = open("notes.txt", "w")

file.write("Python is a programming language.\n")
file.write("Python is easy to learn.\n")
file.write("File handling is important.\n")
file.write("Exception handling manages errors.\n")
file.write("Practice makes programming better.\n")

file.close()

# Reading the file
file = open("notes.txt", "r")

result = file.readlines()

print("All Sentences:")
for line in result:
    print(line, end="")

# Counting lines
print("\nTotal Number of Lines:", len(result))

file.close()
