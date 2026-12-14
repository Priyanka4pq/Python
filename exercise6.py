# Write a Library class with no_of_books and books as two instance variables. write a program to create
# a library from this Library class and show how you can print all books, add a book and get the no. of books using 
# different methods. Show that your program doesn't persist the books after the program is stopped!



# class Library:
#     def __init__(self):
#         self.books = []     # books and no_of_books are two instance variable
#         self.no_of_books = 0

#     def add_book(self, book):
#         self.books.append(book)
#         self.no_of_books += 1

#     def show_books(self):
#         print("\nBooks available in the library:")
#         for book in self.books:
#             print(book)

#     def get_no_of_books(self):
#         return self.no_of_books


# lib = Library()

# while True:
#     print("\n1. Add Book")
#     print("2. Show Books")
#     print("3. Total Number of Books")
#     print("4. Exit")

#     choice = int(input("\nEnter your choice: "))

#     if choice == 1:
#         book = input("Enter book name: ")
#         lib.add_book(book)
#         print("Book added successfully!")

#     elif choice == 2:
#         lib.show_books()

#     elif choice == 3:
#         print("Total books:", lib.get_no_of_books())

#     elif choice == 4:
#         print("Exiting Library...")
#         break

#     else:
#         print("Invalid choice!")




class Library:
    def __init__(self):
        self.books = []
        self.no_of_books = 0

    def add_book(self, book):
        self.books.append(book)
        self.no_of_books += 1

    def see_no_of_books(self):
        return self.no_of_books

    def show_books(self):
        print("Books available in Library : ")
        for book in self.books:
            print(book)


obj = Library()

while True:
    print("1 for add books")
    print("2 for see no. of books")
    print("3 Show books")
    print("4 EXIT")
    
    choice = int(input("Enter your Choice! "))

    if choice == 1:
        book = input("Enter book name : ")
        obj.add_book(book)
        print("Bokk added successfully")
    elif choice == 2:
        print("total books : ",obj.see_no_of_books())
    elif choice == 3:
        obj.show_books()
    elif choice == 4:
        break
    else:
        print("Invalid choice!!!")


