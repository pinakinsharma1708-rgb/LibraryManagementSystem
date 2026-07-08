import json
import os
from datetime import datetime


class Book:
    def __init__(self, book_id, title, author, copies):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.copies = copies
        self.available = copies

    def to_dict(self):
        return self.__dict__

    def __str__(self):
        return f"[{self.book_id}] {self.title} by {self.author} " \
               f"({self.available}/{self.copies} available)"


class Member:
    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = name
        self.borrowed_books = []

    def to_dict(self):
        return self.__dict__

    def __str__(self):
        return f"Member[{self.member_id}] {self.name} " \
               f"- Borrowed: {len(self.borrowed_books)}"


class BookNotAvailableError(Exception):
    pass


class LibraryManagementSystem:
    DATA_FILE = "library_data.json"

    def __init__(self):
        self.books = {}
        self.members = {}
        self.transactions = []
        self.load_data()

    # Book Operations
    def add_book(self, book_id, title, author, copies):
        if book_id in self.books:
            print("Book ID already exists.")
            return
        self.books[book_id] = Book(book_id, title, author, copies)
        print(f"Book '{title}' added successfully.")

    def remove_book(self, book_id):
        if book_id in self.books:
            del self.books[book_id]
            print("Book removed.")
        else:
            print("Book not found.")

    def search_book(self, keyword):
        results = [b for b in self.books.values()
                   if keyword.lower() in b.title.lower()
                   or keyword.lower() in b.author.lower()]
        return results

    # Member Operations
    def add_member(self, member_id, name):
        if member_id in self.members:
            print("Member ID already exists.")
            return
        self.members[member_id] = Member(member_id, name)
        print(f"Member '{name}' registered successfully.")

    # Transactions
    def issue_book(self, book_id, member_id):
        try:
            book = self.books.get(book_id)
            member = self.members.get(member_id)

            if not book or not member:
                raise ValueError("Invalid book or member ID.")
            if book.available <= 0:
                raise BookNotAvailableError(
                    f"'{book.title}' is currently unavailable.")

            book.available -= 1
            member.borrowed_books.append(book_id)
            self.transactions.append({
                "type": "ISSUE", "book_id": book_id, "member_id": member_id,
                "date": str(datetime.now())
            })
            print(f"'{book.title}' issued to {member.name}.")

        except (ValueError, BookNotAvailableError) as e:
            print("Error:", e)

    def return_book(self, book_id, member_id):
        book = self.books.get(book_id)
        member = self.members.get(member_id)

        if book and member and book_id in member.borrowed_books:
            book.available += 1
            member.borrowed_books.remove(book_id)
            self.transactions.append({
                "type": "RETURN", "book_id": book_id, "member_id": member_id,
                "date": str(datetime.now())
            })
            print(f"'{book.title}' returned by {member.name}.")
        else:
            print("Invalid return request.")

    # Reports
    def show_all_books(self):
        if not self.books:
            print("No books in library.")
        for book in self.books.values():
            print(book)

    def show_all_members(self):
        for member in self.members.values():
            print(member)

    # Persistence
    def save_data(self):
        data = {
            "books": {k: v.to_dict() for k, v in self.books.items()},
            "members": {k: v.to_dict() for k, v in self.members.items()},
            "transactions": self.transactions
        }
        with open(self.DATA_FILE, "w") as f:
            json.dump(data, f, indent=4)
        print("Data saved successfully.")

    def load_data(self):
        if not os.path.exists(self.DATA_FILE):
            return
        with open(self.DATA_FILE, "r") as f:
            data = json.load(f)

        for bid, bdata in data.get("books", {}).items():
            b = Book(bdata["book_id"], bdata["title"],
                     bdata["author"], bdata["copies"])
            b.available = bdata["available"]
            self.books[bid] = b

        for mid, mdata in data.get("members", {}).items():
            m = Member(mdata["member_id"], mdata["name"])
            m.borrowed_books = mdata["borrowed_books"]
            self.members[mid] = m

        self.transactions = data.get("transactions", [])


# Driver / CLI Menu
def main():
    lms = LibraryManagementSystem()

    menu = """
    ===== LIBRARY MANAGEMENT SYSTEM =====
    1. Add Book
    2. Register Member
    3. Issue Book
    4. Return Book
    5. Search Book
    6. Show All Books
    7. Show All Members
    8. Save & Exit
    """

    while True:
        print(menu)
        choice = input("Enter choice: ")

        if choice == "1":
            bid = input("Book ID: ")
            title = input("Title: ")
            author = input("Author: ")
            copies = int(input("Number of copies: "))
            lms.add_book(bid, title, author, copies)

        elif choice == "2":
            mid = input("Member ID: ")
            name = input("Name: ")
            lms.add_member(mid, name)

        elif choice == "3":
            bid = input("Book ID: ")
            mid = input("Member ID: ")
            lms.issue_book(bid, mid)

        elif choice == "4":
            bid = input("Book ID: ")
            mid = input("Member ID: ")
            lms.return_book(bid, mid)

        elif choice == "5":
            keyword = input("Search keyword: ")
            for b in lms.search_book(keyword):
                print(b)

        elif choice == "6":
            lms.show_all_books()

        elif choice == "7":
            lms.show_all_members()

        elif choice == "8":
            lms.save_data()
            print("Goodbye!")
            break

        else:
            print("Invalid choice, try again.")


if __name__ == "__main__":
    main()