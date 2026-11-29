# Smart Library Management System
# Unit 1 - Python Programming

# Empty list to store all books
library = []



# STEP 1: Add a new book
def add_book():
    print("\n--- Add a New Book ---")

    book_id = input("Enter Book ID: ").strip()

    # Check if Book ID already exists
    for book in library:
        if book["book_id"] == book_id:
            print("Error: This Book ID already exists.")
            return

    title = input("Enter Book Title: ").strip()
    author = input("Enter Author Name: ").strip()

    # Get number of copies
    try:
        copies = int(input("Enter Total Number of Copies: "))

        if copies <= 0:
            print("Error: Number of copies must be greater than 0.")
            return

    except ValueError:
        print("Error: Please enter a whole number.")
        return

    # Create a book record
    book = {
        "book_id": book_id,
        "title": title,
        "author": author,
        "total_copies": copies,
        "available_copies": copies
    }

    # Add book to library
    library.append(book)

    print("Book added successfully!")


# STEP 2: Display all books
def display_books():
    print("\n--- Library Book List ---")

    if len(library) == 0:
        print("No books available.")
        return

    print("\nID\tTitle\t\tAuthor\t\tTotal\tAvailable")
    print("-" * 60)

    for book in library:
        print(
            book["book_id"], "\t",
            book["title"], "\t",
            book["author"], "\t",
            book["total_copies"], "\t",
            book["available_copies"]
        )


# STEP 3: Search for a book
def search_book():
    print("\n--- Search a Book ---")

    keyword = input("Enter Book ID or Title: ").strip().lower()
    found = False

    for book in library:
        if (keyword == book["book_id"].lower() or
                keyword in book["title"].lower()):

            print("\nBook Found!")
            print("Book ID:", book["book_id"])
            print("Title:", book["title"])
            print("Author:", book["author"])
            print("Total Copies:", book["total_copies"])
            print("Available Copies:", book["available_copies"])

            found = True

    if not found:
        print("No matching book found.")


# STEP 4: Issue a book
def issue_book():
    print("\n--- Issue a Book ---")

    book_id = input("Enter Book ID to issue: ").strip()

    for book in library:
        if book["book_id"] == book_id:

            if book["available_copies"] > 0:
                book["available_copies"] -= 1

                print("Book issued successfully!")
                print("Available copies:", book["available_copies"])
            else:
                print("Sorry, this book is out of stock.")

            return

    print("Error: Book ID not found.")


# STEP 5: Return a book
def return_book():
    print("\n--- Return a Book ---")

    book_id = input("Enter Book ID to return: ").strip()

    for book in library:
        if book["book_id"] == book_id:

            if book["available_copies"] < book["total_copies"]:
                book["available_copies"] += 1

                print("Book returned successfully!")
                print("Available copies:", book["available_copies"])
            else:
                print("Error: All copies are already in the library.")

            return

    print("Error: Book ID not found.")


# Display the main menu
def display_menu():
    print("\n===== SMART LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Add a New Book")
    print("2. Display All Books")
    print("3. Search a Book")
    print("4. Issue a Book")
    print("5. Return a Book")
    print("6. Exit")


# Main program
def main():

    while True:
        display_menu()

        choice = input("Enter your choice (1-6): ")

        if choice == "1":
            add_book()

        elif choice == "2":
            display_books()

        elif choice == "3":
            search_book()

        elif choice == "4":
            issue_book()

        elif choice == "5":
            return_book()

        elif choice == "6":
            print("Thank you for using the Smart Library Management System.")
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please enter a number from 1 to 6.")


# Start the program
if __name__ == "__main__":
    main()
