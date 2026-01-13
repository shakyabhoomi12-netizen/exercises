class Library:
   def __init__(self):
      self.noOfBooks=0
      self.books=[]
   def addBook(self,book):
      self.books.append(book)
      self.noOfBooks=len(self.books)
      print(f"{book} has been added to the library")

   def showBooks(self):
      print(f"The books in the library are: {self.noOfBooks}")
      print("The books in the library are: ")
      for book in self.books:
         print(book)

book1=Library()    
book1.addBook("Bhoomi")
book1.addBook("Nikhil")
book1.addBook("Shivam")
book1.showBooks()







        
  

  