import datetime
import os
import random
from abc import ABC, abstractmethod


class Car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year

    def display_info(self):
        return f"{self.year} {self.brand} {self.model}"


class Laptop:
    def __init__(self, brand, processor, ram):
        self.brand = brand
        self.processor = processor
        self.ram = ram

    def get_specs(self):
        return f"Brand: {self.brand}\nProcessor: {self.processor}\nRAM: {self.ram}"


class BankAccount:
    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self.__balance = balance

    def deposit(self, amount):
        if amount < 0:
            raise ValueError("Deposit amount cannot be negative.")
        self.__balance += amount
        return f"New balance: P{self.__balance:.2f}"

    def get_balance(self):
        return f"Balance: P{self.__balance:.2f}"


class StudentRecord:
    def __init__(self):
        self.__grades = []

    def add_grade(self, grade):
        self.__grades.append(grade)

    def get_grades(self):
        return self.__grades.copy()


class Person:
    def __init__(self, name):
        self.name = name

    def introduce(self):
        return f"Hi, I'm {self.name}."


class Student(Person):
    def introduce(self):
        return f"Hi, I'm {self.name}, and I'm a student."


class Device:
    def __init__(self, device_name="Generic Device"):
        self.device_name = device_name

    def power_on(self):
        return f"{self.device_name} is turning on"


class Smartphone(Device):
    def power_on(self):
        return f"{self.device_name} is booting up"


class LaptopDevice(Device):
    def power_on(self):
        return f"{self.device_name} is starting Windows"


class Shape:
    def area(self):
        return "Calculating area..."


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius * self.radius


class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width


def start_device(device):
    print(device.power_on())


class MathOperations:
    @staticmethod
    def square(number):
        return number * number


class TemperatureConverter:
    @staticmethod
    def celsius_to_fahrenheit(celsius):
        return celsius * 9 / 5 + 32


class CombinedBalance:
    def __init__(self, balance):
        self.balance = balance

    def __add__(self, other):
        return CombinedBalance(self.balance + other.balance)


class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        return Vector(self.x - other.x, self.y - other.y)

    def __str__(self):
        return f"({self.x}, {self.y})"


class Appliance(ABC):
    @abstractmethod
    def turn_on(self):
        pass


class WashingMachine(Appliance):
    def turn_on(self):
        return "Washing machine is now running."


class Refrigerator(Appliance):
    def turn_on(self):
        return "Refrigerator is now cooling."


class A:
    def show(self):
        return "Class A"


class B(A):
    def show(self):
        return "Class B"


class C(A):
    def show(self):
        return "Class C"


class D(B, C):
    pass


def run_procedure_demos():
    print("1. Creating a Class and Object")
    print(Car("Toyota", "Corolla", 2022).display_info())

    laptop = Laptop("Dell", "Intel Core i7", "16 GB")
    print("\nLaptop Try It:")
    print(laptop.get_specs())

    print("\n2. Encapsulation")
    account = BankAccount("Alice", 5000)
    print(account.deposit(1500))
    print(account.get_balance())

    record = StudentRecord()
    for grade in (90, 85, 88, 92):
        record.add_grade(grade)
    print("Student grades:", record.get_grades())

    print("\n3. Inheritance")
    print(Person("Allen").introduce())
    print(Student("Mark").introduce())

    print("\n4. Polymorphism")
    print(f"Circle area: {Circle(5).area()}")
    print(f"Rectangle area: {Rectangle(4, 6).area()}")
    start_device(Smartphone("Samsung Galaxy"))
    start_device(LaptopDevice("Dell Laptop"))

    print("\n5. Standard Libraries")
    now = datetime.datetime.now()
    print("Current Date and Time:", now.strftime("%Y-%m-%d %H:%M:%S"))
    print("Random number:", random.random())
    print("Operating system:", os.name)

    print("\n6. Static Method")
    number = int(input("Enter a number to square: "))
    print("Square of", number, ":", MathOperations.square(number))

    celsius = float(input("Enter a temperature in Celsius: "))
    fahrenheit = TemperatureConverter.celsius_to_fahrenheit(celsius)
    print(f"{celsius:.2f} C = {fahrenheit:.2f} F")

    print("\n7. Operator Overloading")
    account1 = CombinedBalance(5000)
    account2 = CombinedBalance(3000)
    total_balance = account1 + account2
    print(f"Total Balance: P{total_balance.balance:.2f}")

    vector1 = Vector(3, 4)
    vector2 = Vector(1, 2)
    print("Vector addition:", vector1 + vector2)
    print("Vector subtraction:", vector1 - vector2)

    print("\n8. Abstract Classes")
    print(WashingMachine().turn_on())
    print(Refrigerator().turn_on())

    print("\n9. Method Resolution Order")
    obj = D()
    print(obj.show())
    print(D.mro())


if __name__ == "__main__":
    run_procedure_demos()

