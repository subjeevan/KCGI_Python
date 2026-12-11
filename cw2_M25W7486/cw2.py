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
    # Calling Book(...) will run __init__() as its automatically called to save information on the new object.
    def __init__ (self,book_id, title, author, subject, copies, on_loan):
        self.book_id= book_id
        self.title= title
        self.author= author
        self.subject= subject
        self.copies=copies
        self._on_loan = on_loan

    # This is a method as its inside the Class and can be Called like book.on_shelf().
    def on_shelf(self):
        return self.copies - self._on_loan

    # Calling print(book) calls this __str__() method to get readable text
    def __str__(self):
        return f"{self.book_id}. {self.title} by {self.author} | {self.subject} | {self._on_loan}/{self.copies} on loan | {self.on_shelf()} on the shelf"
#Part 3 – Protect the copies on loan (1.5 points)

    # Calling book.get_on_loan() runs this getter and returns the saved loan count.
    def get_on_loan(self):
        return self._on_loan

    # Calling book.set_on_loan(value) runs this setter to check and save the value.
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
    # Calling TextBook(...) runs this __init__(); super().__init__(...) then calls
    # Book.__init__() to save shared details before this saves the year.
    def __init__(self, book_id, title, author, subject, copies, on_loan,year):
        super().__init__(book_id, title, author, subject, copies, on_loan)
        self.year= year 

    # Calling print(textbook) calls this __str__(); super().__str__() calls
    # Book.__str__() for the shared description, then this adds the year.
    def __str__(self):
        return f"{super().__str__()}| textbook (year {self.year})"
# maths = TextBook(3, "Math Steps 2", "Tanaka", "Math", 20, 12, 2)
# print(maths)
# print(maths.on_shelf())
#Part 5 – A list of objects from the data (1 point)
# Create one Book or TextBook object for each dictionary in book_data.
books = []
for data in book_data:
    # print (data["year"])
    if data["year"]==0:
        # Book(...) calls Book.__init__() to create a normal book object.
        book=Book(data["id"],data["title"],data["author"],data["subject"],data["copies"],data["on_loan"])
        # print(book)
        books.append(book)  # append() adds this object to the books list.
    else:
        # TextBook(...) calls TextBook.__init__() to create a textbook object.
        textbook=TextBook(data["id"],data["title"],data["author"],data["subject"],data["copies"],data["on_loan"],data["year"])
        # print(textbook)
        books.append(textbook)  # append() adds this object to the books list.
# len(books) counts the list items; print(...) displays that count.
print(f"Loaded {len(books)} books.")
#Part 6 – The menu loop (2 points)
# Keep showing the menu until the user chooses 0.
while True:
    print("""=== School Library Shelf ===
1 List all books
2 Find a book by title
3 Change copies on loan
4 Books per subject
0 Quit""")
    # get_init(...) asks for and returns a valid menu number.
    choose=get_init("Choose: ",0,4)
    if choose==1:
        # print(book) calls Book.__str__() or TextBook.__str__() for each object.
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
        # book.get_on_loan() calls the getter; print(...) displays its returned value.
        print(f"On loan now: {book.get_on_loan()} of {book.copies}")
        try:
            # get_init(...) gets the number; book.set_on_loan(...) calls the setter
            # to validate and save it. print(book) then calls its __str__() method.
            loan=get_init("New copies on loan: ", 0, 100)
            book.set_on_loan(loan)
            print(f"Changed: {book}")
        except ValueError as e:
            print (f"Not changed: {e}")
    elif choose==4:
        # Count how many books have each subject.
        counts = {}
        for book in books:
            subject = book.subject
            if subject in counts:
                counts[subject] += 1
            else:
                counts[subject] = 1

        # counts.items() gives each subject/count pair; print(...) displays each pair.
        for subject, count in counts.items():
            print(f"{subject}: {count}")
    elif choose==0:
        # End the menu loop and quit the program.
        break
