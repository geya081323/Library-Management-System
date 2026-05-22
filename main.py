from models import LibraryService, BookNotFoundError, MemberNotFoundError, BookUnavailableError


def main():
    service = LibraryService()

    while True:
        print("\n--- LIBRARY MANAGEMENT SYSTEM ---")
        print("1. Add Book")
        print("2. Register Member")
        print("3. Borrow Book")
        print("5. View Books")
        print("6. View Members")
        print("7. View Loans")
        print("8. Exit")

        choice = input("Enter your choice: ").strip()

        # 1. Add Book Flowchart
        if choice == "1":
            book_id = input("Input: Book ID: ")
            title = input("Input: Book Title: ")
            author = input("Input: Book Author: ")

            book = service.add_book(book_id, title, author)
            print(f"Book added: {book.title}")

        # 2. Register Member Flowchart
        elif choice == "2":
            member_id = input("Input: Member ID: ")
            name = input("Input: Member Name: ")
            email = input("Input: Member Email: ")

            member = service.register_member(member_id, name, email)
            print(f"Member registered: {member.name}")

        # 3. Borrow Book Flowchart
        elif choice == "3":
            book_id = input("Input: Book ID: ")
            member_id = input("Input: Member ID: ")

            try:
                loan = service.borrow_book(book_id, member_id)
                print(f"{loan.member.name} borrowed {loan.book.title}")
            except (BookNotFoundError, MemberNotFoundError, BookUnavailableError) as e:
                print(f"Output: {e}")

        # 5. View Books Flowchart
        elif choice == "5":
            books = service.view_books()
            if not books:
                print("Output: No books found.")
            else:
                print("Books:")
                for book in books:
                    status = "Available" if book.available else "Borrowed"
                    print(f"{book.book_id} - {book.title} by {book.author} [{status}]")

        # 6. View Members Flowchart
        elif choice == "6":
            members = service.view_members()
            if not members:
                print("Output: No members found.")
            else:
                print("Members:")
                for member in members:
                    print(f"{member.member_id} - {member.name} ({member.email})")

        # 7. View Loans Flowchart
        elif choice == "7":
            loans = service.view_loans()
            if not loans:
                print("Output: No loans found.")
            else:
                print("Loans:")
                for loan in loans:
                    status = "Active" if loan.is_active else "Closed"
                    print(f"{loan.loan_id} - {loan.member.name} borrowed {loan.book.title} [{status}]")

        # 8. Exit Flowchart
        elif choice == "8":
            print('Output: "Program closed."')
            print("Execute break statement")
            break

        else:
            print("Invalid choice. Please pick from the menu items.")


if __name__ == "__main__":
    main()