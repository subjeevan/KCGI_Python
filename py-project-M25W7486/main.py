# Increment 0 – Starlight Cinema.
# Film class: stores information about each film
class Film:
        # Constructor: initializes film details
    def __init__(self,film_id,kind,film_title,movie_type,runtime_min,audience_score,now_showing):
        self.film_id=film_id
        self.kind=kind
        self.film_title=film_title
        self.movie_type=movie_type
        self._runtime_min=runtime_min
        self.audience_score=audience_score
        self.now_showing=now_showing
    # Returns film information as a formatted string   
    def __str__(self):
        now_showing=self.now_showing
        if now_showing==True:
            now_showing= "Now showing"
        else:
            now_showing= "Coming soon"
        return f"ID: {self.film_id} | {self.kind} | {self.film_title} | {self.movie_type} | {self._runtime_min} min | Score: {self.audience_score} | {now_showing}|"
    def get_runtime(self):
        return self._runtime_min

    def set_runtime(self,new_runtime):
        if new_runtime <70 or new_runtime >180:
            raise ValueError("Runtime must be within 70 to 180 (minutes)")
        else:
            self._runtime_min=new_runtime

class Film3d(Film):
    def __init__(self,film_id,kind,film_title,movie_type,runtime_min,audience_score,now_showing,glasses_type):
        super().__init__(film_id,kind,film_title,movie_type,runtime_min,audience_score,now_showing)
        self.glasses_type=glasses_type

    def __str__(self):
        return super().__str__() + f" Glass type {self.glasses_type}"

class Ticket:
    def __init__(self,ticket_id,film_id,viewer_name,seats,show_date,note):
        self.ticket_id=ticket_id
        self.film_id=film_id
        self.viewer_name=viewer_name
        self.seats=seats
        self.show_date=show_date
        self.note=note

    def __str__(self):
        return f"Ticket ID: {self.ticket_id} | Film ID: {self.film_id} | Viewer: {self.viewer_name} | Seats: {self.seats} | Date: {self.show_date} | Note: {self.note}"

def get_int(prompt,low,high):
        while True:
            try:
                value=int(input(prompt))
                if value >high or value <low:
                    print(f"Please enter between {low} and {high}")
                else:
                    return value
            except ValueError:
                print("Please enter Whole number")

def get_float(prmopt,low,high):
    while True:
        try:
            number=float(input(prmopt))
            if number >=low and number <= high:
                return number
            else:
                f"Please enter between {low} and {high}"
        except:
            print("Please Enter a number")

def get_text(prompt,min_len,max_len):
    while True:
            text=input(prompt).strip()
            if len(text) < min_len or len(text) >max_len:
                print("please enter text like YYYY-MM-DD ")
            else:
                return text

films = [
    Film3d(1,"3d", "Little Cloud", "Animation", 84, 3.2, True, "Premium"),
    Film(2,"item", "Kite Kingdom", "Animation", 175, 3.2, True),
    Film(3,"item", "The Quiet Piano", "Drama", 130, 3.3, True),
    Film(4,"item", "Two Rivers", "Drama", 166, 4.9, False),
    Film(5, "item","My Neighbor the Chef", "Comedy", 106, 3.5, True),
]

tickets = [
    Ticket(1, 1, "Sakura Lim", 6, "2027-01-25", "Need wheelchair space"),
    Ticket(2, 3, "Ana Wong", 5, "2027-02-14", ""),
]
print (""" 
1. List all items   
2. Show by id
3. Add an item
4. Change the runtime of an item
5. List the records of an item
0. Quit
""")
    
while True:
    choose=get_int("Choose: ", 0,5)
    if choose==0:
        break
    elif choose==1:
        for film in films:
            print (film)
    elif choose==2:
        length=len(films)
        id = get_int("Item id to show details: ",1,length)     
        film = films[id-1]
        print(film)  
    elif choose==3:
        print("Work in progress...")
        
    elif choose==4:
        length=len(films)
        id=get_int("Item id to change runtime: ",1,length)
        film = films[id-1]
        print(f"Current runtime: {film.get_runtime()}")
        try :
            new=int(input("Enter new runtime (70-180 minutes): "))
            film.set_runtime(new)
            print(f"New runtime: {film.get_runtime()}")
        except ValueError as e:
            print(f"Error: {e}")
    elif choose==5:
        for ticket in tickets:
            print(ticket)
    elif choose==0:
        break
print("Goodbye!")
