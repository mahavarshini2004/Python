nums = set()
for i in range(10):
    num =int(input("Enter number: "))
    nums.add(num)
print("All numbers:",nums)

# add a new number
nums.add(17)
print("All numbers:",nums)

#remove a particular num using discard
nums.discard(3)
print("All numbers:",nums)

#check whether a give number exit in the set using in operator
print(17 in nums)
#union of both set
numbers = {1,2,3,4,5}
union = nums.union(numbers)
print("The union value is:",union)

#intersection of the both set
val = nums.intersection(numbers)
print("The intersection value is",val)

#difference between the 2 sets
val1 = nums.difference(numbers)
print("The difference value is:",val1)

#find unique element using num
res = len(nums)
print("The total number of unique value is:",res)




