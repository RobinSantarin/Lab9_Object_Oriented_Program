class Book:
    def __init__(self, title, author, available=True):
        if not isinstance(title, str) or not title.strip():
            raise ValueError("Book title must be a non-empty string.")
        if not isinstance(author, str) or not author.strip():
            raise ValueError("Author must be a non-empty string.")
        self.title = title.strip()
        self.author = author.strip()
        self.available = available


class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)
        print(f"Added '{book.title}' by {book.author}.")

    def find_book(self, title):
        for book in self.books:
            if book.title.lower() == title.strip().lower():
                return book
        return None

    def borrow_book(self, title):
        book = self.find_book(title)
        if book is None:
            print("The book does not exist.")
        elif not book.available:
            print("The book is already borrowed.")
        else:
            book.available = False
            print(f"Borrowed '{book.title}'.")

    def return_book(self, title):
        book = self.find_book(title)
        if book is None:
            print("The book does not exist.")
        elif book.available:
            print("The book is not currently borrowed.")
        else:
            book.available = True
            print(f"Returned '{book.title}'.")

    def show_books(self):
        if not self.books:
            print("No books in the library.")
            return
        print("Library Books:")
        for book in self.books:
            status = "Available" if book.available else "Borrowed"
            print(f"- {book.title} by {book.author} [{status}]")


class Employee:
    def __init__(self, name, hourly_wage, hours_worked):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Employee name must be a non-empty string.")
        if hourly_wage < 0:
            raise ValueError("Hourly wage cannot be negative.")
        if hours_worked < 0:
            raise ValueError("Hours worked cannot be negative.")
        self.name = name.strip()
        self.hourly_wage = hourly_wage
        self.hours_worked = hours_worked

    def calculate_pay(self):
        regular_hours = min(self.hours_worked, 160)
        overtime_hours = max(self.hours_worked - 160, 0)
        base_salary = regular_hours * self.hourly_wage
        overtime_pay = overtime_hours * self.hourly_wage * 1.5
        return base_salary, overtime_pay


class Product:
    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock


class ShoppingCart:
    def __init__(self, products):
        self.products = products
        self.cart = {}

    def add_item(self, name, quantity):
        product = next((item for item in self.products if item.name.lower() == name.lower()), None)
        if product is None:
            print("Invalid product selection.")
            return
        if quantity < 1:
            print("Quantity must be at least 1.")
            return
        current_quantity = self.cart.get(product.name, 0)
        if current_quantity + quantity > product.stock:
            print("Insufficient stock.")
            return
        self.cart[product.name] = current_quantity + quantity
        print(f"Added {quantity} x {product.name}.")

    def remove_item(self, name):
        if name not in self.cart:
            print("The item is not in the cart.")
            return
        del self.cart[name]
        print(f"Removed {name} from the cart.")

    def get_total(self):
        total = 0
        for name, quantity in self.cart.items():
            product = next(item for item in self.products if item.name == name)
            total += product.price * quantity
        return total

    def show_cart(self):
        if not self.cart:
            print("Cart is empty.")
            return
        print("Shopping Cart:")
        for name, quantity in self.cart.items():
            product = next(item for item in self.products if item.name == name)
            print(f"- {name} x {quantity}: P{product.price * quantity:.2f}")
        print(f"Total: P{self.get_total():.2f}")


def run_library_system():
    print("\n=== Library Book Management System ===")
    library = Library()
    count = int(input("Enter number of books to add: "))
    for index in range(count):
        print(f"\nBook {index + 1}")
        title = input("Title: ").strip()
        author = input("Author: ").strip()
        try:
            library.add_book(Book(title, author))
        except ValueError as error:
            print(error)
    library.show_books()

    action = input("\nEnter B to borrow, R to return, or N to finish: ").strip().upper()
    while action in ("B", "R"):
        title = input("Enter book title: ")
        if action == "B":
            library.borrow_book(title)
        else:
            library.return_book(title)
        library.show_books()
        action = input("\nEnter B to borrow, R to return, or N to finish: ").strip().upper()


def run_payroll_system():
    print("\n=== Employee Payroll System ===")
    count = int(input("Enter number of employees: "))
    if count < 1:
        print("At least one employee must be entered.")
        return

    employees = []
    for index in range(count):
        print(f"\nEmployee {index + 1}")
        name = input("Name: ").strip()
        hourly_wage = float(input("Hourly wage: "))
        hours_worked = float(input("Total hours worked: "))
        try:
            employees.append(Employee(name, hourly_wage, hours_worked))
        except ValueError as error:
            print(error)

    print("\nPayroll Summary:")
    for employee in employees:
        base_salary, overtime_pay = employee.calculate_pay()
        print(
            f"- {employee.name}: {employee.hours_worked:.2f} hours, "
            f"Base Salary: P{base_salary:.2f}, Overtime Pay: P{overtime_pay:.2f}"
        )


def run_shopping_cart_system():
    print("\n=== Online Shopping Cart System ===")
    products = [
        Product("Laptop", 35000, 3),
        Product("Headphones", 1500, 10),
        Product("Mouse", 750, 15),
    ]

    for index, product in enumerate(products, start=1):
        print(f"{index}. {product.name} - P{product.price:.2f} (Stock: {product.stock})")

    cart = ShoppingCart(products)
    while True:
        action = input("\nA=add, R=remove, V=view, C=checkout: ").strip().upper()
        if action == "A":
            selection = input("Enter product name: ").strip()
            quantity = int(input("Enter quantity: "))
            cart.add_item(selection, quantity)
        elif action == "R":
            selection = input("Enter product name to remove: ").strip()
            cart.remove_item(selection)
        elif action == "V":
            cart.show_cart()
        elif action == "C":
            cart.show_cart()
            break
        else:
            print("Invalid action.")


if __name__ == "__main__":
    run_library_system()
    run_payroll_system()
    run_shopping_cart_system()
