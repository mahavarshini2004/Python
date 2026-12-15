#1.
class Student:

    def __init__(self, name, marks):
        self.__name = name
        self.__marks = marks

    def update_marks(self, marks):
        self.__marks = marks
        print("Marks updated successfully!")

    def display_details(self):
        print("Student Name:", self.__name)
        print("Student Marks:", self.__marks)


# Creating object
s1 = Student("Maha", 85)

# Display student details
s1.display_details()

# Updating marks
s1.update_marks(95)

# Display updated details
s1.display_details()

# Trying to access private variable directly
print(s1.__marks)


#2.

class Vehicle:

    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def display_vehicle(self):
        print("Brand:", self.brand)
        print("Model:", self.model)


class Car(Vehicle):

    def __init__(self, brand, model, fuel, seats):
        super().__init__(brand, model)
        self.fuel = fuel
        self.seats = seats

    def display_car(self):
        self.display_vehicle()
        print("Fuel Type:", self.fuel)
        print("Number of Seats:", self.seats)


class Bike(Vehicle):

    def __init__(self, brand, model, engine, mileage):
        super().__init__(brand, model)
        self.engine = engine
        self.mileage = mileage

    def display_bike(self):
        self.display_vehicle()
        print("Engine Capacity:", self.engine)
        print("Mileage:", self.mileage)


# Creating Car object
car1 = Car("Toyota", "Innova", "Diesel", 7)

print("Car Details")
car1.display_car()

print()

# Creating Bike object
bike1 = Bike("Yamaha", "R15", "155cc", "45 km/l")

print("Bike Details")
bike1.display_bike()