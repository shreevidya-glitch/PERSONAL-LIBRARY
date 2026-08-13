print("===== PERSONAL LIBRARY =====")

books = []

while True:
    print("\n1. Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        book = input("Enter book name: ")
        books.append(book)
        print("Book added!")

    elif choice == "2":
        if len(books) == 0:
            print("Library is empty.")
        else:
            print("\nYour Books:")
            for i, book in enumerate(books, 1):
                print(i, ".", book)

    elif choice == "3":
        search = input("Enter book to search: ").lower()

        if search in [book.lower() for book in books]:
            print("Book found!")
        else:
            print("Book not found.")

    elif choice == "4":
        print("Thank you for using Personal Library!")
        break

    else:
        print("Invalid choice!")