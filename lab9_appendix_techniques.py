from abc import ABC, abstractmethod
from dataclasses import dataclass


class InvalidAgeError(Exception):
    pass


class Animal(ABC):
    @abstractmethod
    def sound(self):
        pass


class Dog(Animal):
    def sound(self):
        return "Woof"


@dataclass
class Student:
    name: str
    age: int
    course: str


class Temperature:
    def __init__(self, celsius):
        self._celsius = celsius

    @property
    def fahrenheit(self):
        return self._celsius * 9 / 5 + 32


class Engine:
    def start(self):
        print("Engine started")


class Car:
    def __init__(self):
        self.engine = Engine()

    def drive(self):
        self.engine.start()
        print("Car is moving")


def set_age(age):
    if age < 0:
        raise InvalidAgeError("Age cannot be negative")
    return age


def demonstrate_appendix_techniques():
    print("Abstract class:")
    print(Dog().sound())

    print("\nDataclass:")
    student = Student("Santarin", 18, "ECE")
    print(student)

    print("\nCustom exception:")
    try:
        set_age(-1)
    except InvalidAgeError as error:
        print(type(error).__name__ + ":", error)

    print("\nProperty decorator:")
    print(f"{Temperature(25).fahrenheit:.2f} F")

    print("\nComposition:")
    Car().drive()


if __name__ == "__main__":
    demonstrate_appendix_techniques()

