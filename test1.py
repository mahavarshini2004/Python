#1.Create an abstract class Employee with an abstract method calculate_salary(). Implement it in FullTimeEmployee and PartTimeEmployee using different salary calculations.
from abc import ABC, abstractmethod
class Employee(ABC):
    @abstractmethod
    def calculate_salary(self):
        pass
class FullTimeEmployee(Employee):
    def calculate_salary(self):
        salary = 30000
        print("Full Time Employee Salary:", salary)
class PartTimeEmployee(Employee):
    def calculate_salary(self):
        salary = 10000
        print("Part Time Employee Salary:", salary)

e1 = FullTimeEmployee()
e1.calculate_salary()

e2 = PartTimeEmployee()
e2.calculate_salary()

#2.Create an abstract class Payment with an abstract method make_payment(). Implement it in UPI, CreditCard, and NetBanking, each with its own payment process.
from abc import ABC, abstractmethod
class Payment(ABC):
    @abstractmethod
    def make_payment(self):
        pass
class UPI(Payment):
    def make_payment(self):
        print("Payment done using UPI")
class CreditCard(Payment):
    def make_payment(self):
        print("Payment done using Credit Card")
class NetBanking(Payment):
    def make_payment(self):
        print("Payment done using Net Banking")


p1 = UPI()
p1.make_payment()

p2 = CreditCard()
p2.make_payment()

p3 = NetBanking()
p3.make_payment()

#3.Create a parent class Delivery with a method delivery_time(). Create child classes NormalDelivery and ExpressDelivery and display different delivery times.
class Delivery:
    def delivery_time(self):
        print("Delivery time is 60 minutes")
class NormalDelivery(Delivery):
    def delivery_time(self):
        print("Normal Delivery: 60 minutes")
class ExpressDelivery(Delivery):
    def delivery_time(self):
        print("Express Delivery: 20 minutes")


d1 = NormalDelivery()
d1.delivery_time()

d2 = ExpressDelivery()
d2.delivery_time()


#4.Create a parent class Electricity with a method calculate_bill(). Create child classes Domestic and Commercial and override the method to calculate their bills using different rates.
class Electricity:
    def calculate_bill(self, units):
        print("Electricity Bill")

class Domestic(Electricity):
    def calculate_bill(self, units):
        bill = units * 5
        print("Domestic Bill:", bill)
class Commercial(Electricity):
    def calculate_bill(self, units):
        bill = units * 10
        print("Commercial Bill:", bill)


d1 = Domestic()
d1.calculate_bill(100)

c1 = Commercial()
c1.calculate_bill(100)
