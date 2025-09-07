class Book:
    def __init__(self, title, author):
        self.__title = title
        self.__author = author
        self.__is_borrowed = False
    
    def get_info(self):
        print(f"Title: {self.__title}")
        print(f"Author: {self.__author}")
    
    def borrow(self):
        self.__is_borrowed = True
    
    def is_borrowed(self):
        return self.__is_borrowed

class FictionBook(Book):
    def __init__(self, title, author, genre):
        super().__init__(title, author)
        self.genre = genre
    
    def get_genre(self):
        return self.genre

class NonFictionBook(Book):
    def __init__(self, title, author, subject):
        super().__init__(title, author)
        self.subject = subject
    
    def get_subject(self):
        return self.subject

class Member:
    def __init__(self, name, member_id):
        self.name = name
        self.member_id = member_id
    
    def get_details(self):
        print(f"Member's Name: {self.name}")
        print(f"Member's ID: {self.member_id}")

book1 = FictionBook("Harry Potter", "J.K. Rowling", "Fantasy")
book2 = NonFictionBook("A Brief History of Time", "Stephen Hawking", "Science")
mem = Member("Rahul", "M102")

print("Before borrowing")
print("-" * 16)
book1.get_info()
print(f"Borrowed: {book1.is_borrowed()}")
print("-" * 30)
book2.get_info()
print(f"Borrowed: {book2.is_borrowed()}")
print("\n")

print("Member details are as follows:")
mem.get_details()
print("\n")

book1.borrow()

print("After borrowing")
print("-" * 16)
book1.get_info()
print(f"Borrowed: {book1.is_borrowed()}")
print("-" * 30)
book2.get_info()
print(f"Borrowed: {book2.is_borrowed()}")
print("\n")
