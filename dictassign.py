emp = {"employee_id":11,"name":"maha","age":21,"dept":"IT","salary":120000}
print(emp)

#display employee's name and salary using keys.
name = emp["name"]
salary = emp["salary"]
print("The employee name and the salary is:",name,salary)

# addition of new key
emp["experience"] = 4
print(emp)

# updation of employee's salary
emp["salary"] = 2000000
print(emp)

#removal of age key
emp.pop("age")
print(emp)

# display all keys
print(emp.keys())

#display all the using values
print(emp.values())
#displaying keys and values using item() using loop
for key,value in emp.items():
    print(key,":",value)

#check whether the key department exist or not

if "dept" in emp:
    print("The department is in the dictionary")

else:
    print("The department is not in the dictionary")