import datetime

# Custom Exceptions for Borrow Book Flowchart
class BookNotFoundError(Exception):
    pass

class MemberNotFoundError(Exception):
    pass

class BookUnavailableError(Exception):
    pass

class Book:
    def __init__(self, book_id, title, author):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.available = True  # Default from flowchart 1

class Member:
    def __init__(self, member_id, name, email):
        self.member_id = member_id
        self.name = name
        self.email = email

class Loan:
    def __init__(self, loan_id, book, member):
        self.loan_id = loan_id
        self.book = book
        self.member = member
        self.is_active = True

class LibraryService:
    def __init__(self):
        # Storage dictionaries and list as specified in flowcharts
        self._books = {}
        self._members = {}
        self._loans = []
        self._loan_counter = 0

    # 1. Add Book Flowchart Logic
    def add_book(self, book_id, title, author):
        new_book = Book(book_id, title, author)
        self._books[book_id] = new_book
        return new_book

    # 2. Register Member Flowchart Logic
    def register_member(self, member_id, name, email):
        new_member = Member(member_id, name, email)
        self._members[member_id] = new_member
        return new_member

    # 3. Borrow Book Flowchart Logic
    def borrow_book(self, book_id, member_id):
        book = self._books.get(book_id)
        if book is None:
            raise BookNotFoundError("Book not found.")

        member = self._members.get(member_id)
        if member is None:
            raise MemberNotFoundError("Member not found.")

        if not book.available:
            raise BookUnavailableError("Book is already borrowed.")

        # If validations pass, execute logic
        book.available = False

        self._loan_counter += 1
        # Generates format like "L01", "L02", etc.
        loan_id = f"L{self._loan_counter:02d}"

        new_loan = Loan(loan_id, book, member)
        self._loans.append(new_loan)
        return new_loan

    # 5. View Books Flowchart Logic
    def view_books(self):
        return list(self._books.values())

    # 6. View Members Flowchart Logic
    def view_members(self):
        return list(self._members.values())

    # 7. View Loans Flowchart Logic
    def view_loans(self):
        return self._loans