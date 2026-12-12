# Control Week 2 – Task B: School Library Shelf
# Student ID: M25W7486
# No AI, no talking. Your own old exercises, your Increment 0 and the slides are allowed.
# ---------- Data for Part 5 (do not change) ----------
# One dictionary = one book on the shelf.
# "year" 0 = a normal book. "year" 1, 2 or 3 = a textbook for that school year.
book_data = [
    {"id": 1, "title": "Python for Kids", "author": "Mori", "subject": "Computers", "copies": 4, "on_loan": 1, "year": 0},
    {"id": 2, "title": "World History", "author": "Garcia", "subject": "History", "copies": 3, "on_loan": 3, "year": 0},
    {"id": 3, "title": "Math Steps 2", "author": "Tanaka", "subject": "Math", "copies": 20, "on_loan": 12, "year": 2},
    {"id": 4, "title": "Space and Stars", "author": "Okafor", "subject": "Science", "copies": 5, "on_loan": 2, "year": 0},
    {"id": 5, "title": "Easy Chemistry", "author": "Lee", "subject": "Science", "copies": 6, "on_loan": 0, "year": 0},
    {"id": 6, "title": "Math Steps 1", "author": "Tanaka", "subject": "Math", "copies": 25, "on_loan": 19, "year": 1},
]


# ---------- Write your code below this line (Part 1 to Part 7) ----------

# Part 1 – Input helper (1.5 points)
def get_init(prompt,low,high):
    while True:
        try:
            copies=int(input(prompt))
            if copies > high or copies < low:
                print(f"Please enter a number from {low } to {high}.")
            else:
                return copies
        except ValueError:
            print (" Please enter Whole number")

# copies=get_init("How many Copies? ",1,5)
# print(f"OK: {copies}")
# Part 2 – The class Book (1.5 points)

class Book:
    # init method is called when Class Book id called to create object. it saves details of the book in object.
    def __init__ (self,book_id, title, author, subject, copies, on_loan):
        self.book_id= book_id
        self.title= title
        self.author= author
        self.subject= subject
        self.copies=copies
        self._on_loan = on_loan

    # this method substract the copies on loan from total copies.
    def on_shelf(self):
        return self.copies - self._on_loan

    # str method is called to display the object details in readabl format. here it returns the book details.
    def __str__(self):
        return f"{self.book_id}. {self.title} by {self.author} | {self.subject} | {self._on_loan}/{self.copies} on loan | {self.on_shelf()} on the shelf"
#Part 3 – Protect the copies on loan (1.5 points)

    # it is get method which returns the protected data as outside the class we can not access protected data directly.
    def get_on_loan(self):
        return self._on_loan

    # it is set method which validates data and return the protected data after saving it in the object.
    def set_on_loan(self, new_on_loan):
        if new_on_loan < 0 or new_on_loan > self.copies:
            raise ValueError(f"Copies on loan must be 0 to {self.copies}.")
        self._on_loan = new_on_loan
        return self._on_loan
# book = Book(1, "Python for Kids", "Mori", "Computers", 4, 1)
# book.set_on_loan(4)
# print(book.get_on_loan())
# book.set_on_loan(5)
#Part 4 – The child class TextBook (1.5 points)
# A TextBook is a Book with one extra detail: its school year.
class TextBook(Book):
    # this is child class of Book class which inherits all metods and attributes of book. super() is used to call the parent class
    # init method to save common details of book and then add year attribute to the object.
    def __init__(self, book_id, title, author, subject, copies, on_loan,year):
        super().__init__(book_id, title, author, subject, copies, on_loan)
        self.year= year 

    # str method to display object details from both parent and child class.
    def __str__(self):
        return f"{super().__str__()}| textbook (year {self.year})" #gets data from parent class and add year attribute to it.
# maths = TextBook(3, "Math Steps 2", "Tanaka", "Math", 20, 12, 2)
# print(maths)
# print(maths.on_shelf())
#Part 5 – A list of objects from the data (1 point)
books = []      #creates an empty list to store the book objects.
for data in book_data:      #book_data is list and inside it had dictionaries; it gets each dictionary from book_data list and saves it inside data variable.
    # print (data)  #prints each dictionary from the list.
    # print (data["year"]).   # prints value of year key from data.
        
    if data["year"]==0:    
        # creates a book object by calling Book.__init__() constructor automatically and passes the data from the dictionary.
        book=Book(data["id"],data["title"],data["author"],data["subject"],data["copies"],data["on_loan"])
        # print(book)
        books.append(book)  # append() is function that adds this object to the books list.
    else:
        # textbook objected is created by calling child class TextBook.
        textbook=TextBook(data["id"],data["title"],data["author"],data["subject"],data["copies"],data["on_loan"],data["year"])
        # print(textbook)
        books.append(textbook)  # this also adds the textbook object to the books list.
print(f"Loaded {len(books)} books.")   #len function takes books list and returns the number of objects in it.
#Part 6 – The menu loop (2 points)
# Keep showing the menu until the user chooses 0.
while True:
    print("""=== School Library Shelf ===
1 List all books
2 Find a book by title
3 Change copies on loan
4 Books per subject
0 Quit""")
    choose=get_init("Choose: ",0,4) # calling function get_init to get the user input and validate it.
    if choose==1:
        print(type(books))
        print(type(book_data))
        # print(book) calls Book.__str__() or TextBook.__str__() for each object.
        # print(books)
        for book in books: 
            print(book)

    elif choose==2:
        # Search titles without caring about uppercase or lowercase letters.
        title=input("Part of the title: ").strip().lower()
        found=False
        for book in books:
            if title in book.title.lower():
                print (book)
                found=True
        if found==False:
            print("No book Found")
    elif choose==3:
        # Use the entered ID to select a book from the list (IDs start at 1).
        id=get_init("Book ID: ",1,len(books))
        book=books[id-1]
        print(f"On loan now: {book.get_on_loan()} of {book.copies}")
        try:    #this will catch the error and print the error using excpt block
            loan=get_init("New copies on loan: ", 0, 100)
            book.set_on_loan(loan)
            print(f"Changed: {book}")
        except ValueError as e: #value error is raised in set_on_loan method and saved in e variable and then printed.
            print (f"Not changed: {e}")
    elif choose==4:
        counts = {} #creates an empty dictionary
        for book in books:  #gets each book object from books list and saves in book
            subject = book.subject    #since book is an object .subject is used to get the subject attribute.
            if subject in counts:       #if subject is already in counts dictinary then adds 1 to value.
                counts[subject] += 1    
            else:
                counts[subject] = 1.       #if subject is not in counts then addds subject as key and 1 as value.
        for subject, count in counts.items():       #subject is key and count is value from items() method
            print(f"{subject}: {count}")
    elif choose==0:
        # End the menu loop and quit the program.
        break
