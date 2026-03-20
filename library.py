# Library Management System (Console Based)

class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def __str__(self):
        return f"{self.title} by {self.author}"


class Customer:
    def __init__(self, name):
        self.name = name
        self.borrowed_books = []


# Initial Data
books = [
    Book("Python Basics", "Guido van Rossum"),
    Book("OOP Concepts", "Bjarne Stroustrup")
]

customers = []


# ================= HELPER FUNCTIONS =================

def find_customer(name):
    for c in customers:
        if c.name.lower() == name.lower():
            return c
    return None


def display_books():
    if not books:
        print("No books available.")
    else:
        print("\nAvailable Books:")
        for i, book in enumerate(books):
            print(f"{i}. {book}")


# ================= STAFF FUNCTIONS =================

def view_customers():
    if not customers:
        print("No customers yet.")
        return

    for c in customers:
        print(f"\nCustomer: {c.name}")
        if not c.borrowed_books:
            print("No borrowed books.")
        else:
            print("Borrowed Books:")
            for b in c.borrowed_books:
                print("-", b)


def add_book():
    title = input("Enter book title: ")
    author = input("Enter author name: ")
    books.append(Book(title, author))
    print("Book added successfully!")


def delete_book():
    display_books()
    try:
        index = int(input("Enter index to delete: "))
        if 0 <= index < len(books):
            removed = books.pop(index)
            print(f"'{removed.title}' deleted successfully!")
        else:
            print("Invalid index!")
    except ValueError:
        print("Invalid input!")


def staff_menu():
    while True:
        print("\n========== Staff Menu ==========")
        print("1. View Customers")
        print("2. Add Book")
        print("3. Delete Book")
        print("4. Back")

        choice = input("Choose: ")

        if choice == "1":
            view_customers()
        elif choice == "2":
            add_book()
        elif choice == "3":
            delete_book()
        elif choice == "4":
            break
        else:
            print("Invalid choice!")


# ================= CUSTOMER FUNCTIONS =================

def borrow_book(customer):
    display_books()
    try:
        index = int(input("Enter book index: "))
        if 0 <= index < len(books):
            book = books.pop(index)
            customer.borrowed_books.append(book)
            print("Book borrowed successfully!")
        else:
            print("Invalid index!")
    except ValueError:
        print("Invalid input!")


def return_book(customer):
    if not customer.borrowed_books:
        print("No books to return.")
        return

    print("\nYour Borrowed Books:")
    for i, book in enumerate(customer.borrowed_books):
        print(f"{i}. {book}")

    try:
        index = int(input("Enter index to return: "))
        if 0 <= index < len(customer.borrowed_books):
            book = customer.borrowed_books.pop(index)
            books.append(book)
            print("Book returned successfully!")
        else:
            print("Invalid index!")
    except ValueError:
        print("Invalid input!")


def customer_menu():
    name = input("Enter your name: ")

    customer = find_customer(name)
    if customer is None:
        customer = Customer(name)
        customers.append(customer)

    while True:
        print("\n========== Customer Menu ==========")
        print("1. View Books")
        print("2. Borrow Book")
        print("3. Return Book")
        print("4. Back")

        choice = input("Choose: ")

        if choice == "1":
            display_books()
        elif choice == "2":
            borrow_book(customer)
        elif choice == "3":
            return_book(customer)
        elif choice == "4":
            break
        else:
            print("Invalid choice!")


# ================= MAIN PROGRAM =================

def main():
    while True:
        print("\n========== Library System ==========")
        print("1. Staff")
        print("2. Customer")
        print("3. Exit")

        choice = input("Choose: ")

        if choice == "1":
            staff_menu()
        elif choice == "2":
            customer_menu()
        elif choice == "3":
            print("Thank you for using Library System!")
            break
        else:
            print("Invalid choice!")


# Run Program
main()