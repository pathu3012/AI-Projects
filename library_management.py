
books = {}

def add_book():
    book_id = input("Enter Book ID: ")
    title = input("Enter Book Title: ")
    author = input("Enter Author Name: ")

    if book_id in books:
        print("Book ID already exists!")
        return

    books[book_id] = {
        "title": title,
        "author": author,
        "available": True
    }

    print("Book added successfully!")

def view_books():
    if not books:
        print("No books available.")
        return

    print("\n===== LIBRARY BOOKS =====")

    for book_id, book in books.items():
        status = "Available" if book["available"] else "Borrowed"

        print("\nBook ID:", book_id)
        print("Title:", book["title"])
        print("Author:", book["author"])
        print("Status:", status)

def search_book():
    book_id = input("Enter Book ID: ")

    if book_id in books:
        book = books[book_id]
        print("Title:", book["title"])
        print("Author:", book["author"])
    else:
        print("Book not found!")

def borrow_book():
    book_id = input("Enter Book ID to borrow: ")

    if book_id not in books:
        print("Book not found!")
    elif not books[book_id]["available"]:
        print("Book is already borrowed!")
    else:
        books[book_id]["available"] = False
        print("Book borrowed successfully!")

def return_book():
    book_id = input("Enter Book ID to return: ")

    if book_id not in books:
        print("Book not found!")
    elif books[book_id]["available"]:
        print("This book was not borrowed.")
    else:
        books[book_id]["available"] = True
        print("Book returned successfully!")

def delete_book():
    book_id = input("Enter Book ID to delete: ")

    if book_id in books:
        del books[book_id]
        print("Book deleted successfully!")
    else:
        print("Book not found!")

while True:
    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Borrow Book")
    print("5. Return Book")
    print("6. Delete Book")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_book()
    elif choice == "2":
        view_books()
    elif choice == "3":
        search_book()
    elif choice == "4":
        borrow_book()
    elif choice == "5":
        return_book()
    elif choice == "6":
        delete_book()
    elif choice == "7":
        print("Thank you!")
        break
    else:
        print("Invalid choice!")
