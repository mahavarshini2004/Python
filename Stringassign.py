
# Get first name and last name from the user
first_name = input("Enter your first name: ")
last_name = input("Enter your last name: ")

# Combine both names using + operator
full_name = first_name + " " + last_name

# Display full name using string formatting
print("Full Name:", full_name)
print("Full Name using format:", "{} {}".format(first_name, last_name))

# Display name in uppercase and lowercase
print("Uppercase:", full_name.upper())
print("Lowercase:", full_name.lower())

# Count total number of characters
print("Total characters:", len(full_name))

# Print each character separately
print("Each character:")
for char in full_name:
    print(char)

# Skip spaces using continue
print("Characters without spaces:")
for char in full_name:
    if char == " ":
        continue
    print(char)

# Check whether full name starts with a particular letter
letter = input("Enter a letter to check: ")

if full_name.startswith(letter):
    print("The name starts with", letter)
else:
    print("The name does not start with", letter)

# Display first 3 and last 3 characters
print("First 3 characters:", full_name[:3])
print("Last 3 characters:", full_name[-3:])
