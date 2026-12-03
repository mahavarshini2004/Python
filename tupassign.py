
# Create a tuple containing 5 product names
products = ("Laptop", "Mobile", "Mouse", "Keyboard", "Laptop")

# Display all products
print("All products:", products)

# Display first and last products
print("First product:", products[0])
print("Last product:", products[-1])

# Display first 3 products
print("First 3 products:", products[:3])

# Check whether a product is available
print("Is Mobile available?", "Mobile" in products)

# Count how many times a product appears
print("Laptop count:", products.count("Laptop"))

# Find the position of a product
print("Mouse position:", products.index("Mouse"))

# Concatenate another tuple
new_products = ("Tablet", "Smartwatch")
all_products = products + new_products

print("After concatenation:", all_products)

# Repeat the tuple twice
print("Repeated tuple:", products * 2)

# Display each product separately
print("Each product:")

for product in products:
    print(product)
