from lab9_procedures import (
    BankAccount,
    Rectangle,
    Refrigerator,
    StudentRecord,
    TemperatureConverter,
    Vector,
)
from lab9_additional_exercises import Employee, Product, ShoppingCart


def test_bank_account():
    account = BankAccount("Test", 100)
    assert account.deposit(50) == "New balance: P150.00"
    assert account.get_balance() == "Balance: P150.00"


def test_student_record():
    record = StudentRecord()
    record.add_grade(90)
    record.add_grade(95)
    assert record.get_grades() == [90, 95]


def test_temperature_and_vector():
    assert abs(TemperatureConverter.celsius_to_fahrenheit(100) - 212) < 0.001
    result = Vector(2, 3) + Vector(4, 5)
    assert (result.x, result.y) == (6, 8)


def test_rectangle_refrigerator():
    assert Rectangle(4, 6).area() == 24
    assert Refrigerator().turn_on() == "Refrigerator is now cooling."


def test_payroll():
    employee = Employee("Santarin", 100, 170)
    base, overtime = employee.calculate_pay()
    assert base == 16000
    assert overtime == 1500


def test_shopping_cart():
    products = [
        Product("Laptop", 35000, 3),
        Product("Mouse", 750, 15),
    ]
    cart = ShoppingCart(products)
    cart.add_item("Laptop", 2)
    cart.add_item("Mouse", 3)
    assert cart.get_total() == 72250
    cart.remove_item("Laptop")
    assert cart.get_total() == 2250


if __name__ == "__main__":
    tests = [
        test_bank_account,
        test_student_record,
        test_temperature_and_vector,
        test_rectangle_refrigerator,
        test_payroll,
        test_shopping_cart,
    ]
    for test in tests:
        test()
    print(f"All {len(tests)} tests passed.")
