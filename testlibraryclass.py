class Book():
    def __init__(self, title, author):
        self.title= title
        self.author= author
        self.is_borrowed= False 
    def borrow(self):
        self.is_borrowed = True
        print(self.title, "Has been borrowed")
    def return_book(self):
        self.is_borrowed = False
        print(self.title, "Has been returned")

Book1 = Book("The Book Thief", "Mark Zusak")
Book2 = Book("The Twits", "Rohald Dahl")
Book3 = Book("Tom Gates", "Bill Gates")

Book1.borrow()
Book1.return_book()
Book2.borrow()
Book2.return_book()
Book3.borrow()
Book3.return_book()
