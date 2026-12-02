#program to find which number is greater
 num1 = int(input("'Enter the number1:"))
 num2 = int(input("'Enter the number2:"))
 num3 = int(input("'Enter the number3:"))
 if num1>num2 and num1>num3:
     print("Number one is greater")
 elif num2>num1 and num2>num3:
     print("Number two is greater")
 else :
    print("Number three  is greater")

 #program to find subject mark using or operator
 sub1 = int(input("Enter the subject1: "))
 sub2 = int(input("Enter the subject2: "))
 sub3 = int(input("Enter the subject3: "))
 if sub1<35 or sub2<35 or sub3<35:
     print("fail")
 else:
     print("pass")

#Program for not operator
dress_color = (input("enter the dress color:"))
dress_color= dress_color.upper()
print(dress_color)
if dress_color != "BLACK":
    print("BUY")
else :
    print("SELL")

#python program to find check whether a customer is eligible or not.
amnt = int(input("Enter the Amount:"))
customer = input("Enter the Customer_type:")
if amnt > 2000 and customer == "member":
    print("eligible for 20% discount")
else:
    print("Not eligible for discount")

# python program to find student exam eligibility
a_p = int(input("enter the attendance percentage:"))
internal_mark = int(input("Enter the Internal mark:"))
if a_p >= 75 and internal_mark >= 40:
    print("Eligible for examination")
else:
    print("Not eligible for examination")