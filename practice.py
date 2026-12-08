# Increment 0 – Starlight Cinema.
class Film:
    def __init__(self,film_id,kind,film_title,movie_type,runtime_min,audience_score,now_showing):
        self.film_id=film_id
        self.kind=kind
        self.film_title=film_title
        self.movie_type=movie_type
        self._runtime_min=runtime_min
        self.audience_score=audience_score
        self.now_showing=now_showing
       
    def __str__(self):
        now_showing=self.now_showing
        if now_showing==True:
            return "Now showing"
        else:
            return "Coming soon"
  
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

# movie=Film(1,"3D","Avatar","Avatar: The Way of Water",112,82,True)   
# print(movie)
# # menu part
# try:
#     # code for menu and stuff
#     movie1=Film3d(1,"3D","Avatar","Action",12,82,True,"Polarized")   
    

# except ValueError as e:
#     # catch whatever error here
#     print(f"Error: {e}")
#     print("Oh no, anyway")

# print(f"{movie1}")

class Ticket:
    def __init__(self,ticket_id,film_id,viewer_name,seats,show_date,note):
        self.ticket=ticket_id
        self.film_id=film_id
        self.viewer_name=viewer_name
        self.seats=seats
        self.show_date=show_date
        self.note=note

    def __str__(self):
        details = f"{self.viewer_name}, {self.seats} seats, show date {self.show_date}"
        if self.note:
            details += f" (note: {self.note})"
        return details


def get_int(prompt,low,high):
    while True:
        try:
            value = int(input(prompt))
            if value > high or value < low:
                print(f"Please enter between {low} and {high}")
            else:
                return value
        except ValueError:
            print("Please enter a whole number")


def get_float(prompt, low, high):
    while True:
        try:
            value = float(input(prompt))
            if low <= value <= high:
                return value
            else:
                print(f"Please enter between {low} and {high}")
        except ValueError:
            print("Please enter a number")

def get_text(prompt,min_len,max_len):
    while True:
        text = input(prompt).strip()
        if len(text) < min_len or len(text) > max_len:
            print(f"Please enter between {min_len} and {max_len} characters")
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


def format_film(film):
    status = "Now showing" if film.now_showing else "Coming soon"
    details = (
        f"{film.film_id}. {film.film} | {film.movie_type} | "
        f"{film.get_runtime()} min | rating {film.audience_score:.1f} | {status}"
    )
    if isinstance(film, Film3d):
        details += f" | 3D | glasses {film.glasses_type}"
    return details


def find_film(film_id):
    return next((film for film in films if film.film_id == film_id), None)


while True:
    print("\n=== Starlight Cinema ===")
    print("1 List all films")
    print("2 Show one film")
    print("3 Add a film")
    print("4 Change the runtime")
    print("5 List the tickets of a film")
    print("0 Quit")

    choose = get_int("Choose: ", 0, 5)
    if choose == 0:
        print("Goodbye!")
        break
    elif choose == 1:
        print(f"--- All films ({len(films)}) ---")
        for film in films:
            print(format_film(film))
    elif choose == 2:
        film_id = get_int("Film id: ", 1, 1000000)
        film = find_film(film_id)
        if film is None:
            print(f"Film id {film_id} was not found.")
        else:
            print(format_film(film))
    elif choose == 3:
        film_id = max((film.film_id for film in films), default=0) + 1
        title = get_text("Film title: ", 1, 100)
        movie_type = get_text("Genre: ", 1, 50)
        kind = get_text("Format (2D/3D): ", 2, 2).upper()
        while kind not in ("2D", "3D"):
            print("Please enter 2D or 3D")
            kind = get_text("Format (2D/3D): ", 2, 2).upper()
        runtime = get_int("Runtime (70-180 minutes): ", 70, 180)
        audience_score = get_float("Audience rating (0-5): ", 0, 5)
        while True:
            showing_input = get_text("Now showing? (y/n): ", 1, 1).lower()
            if showing_input in ("y", "n"):
                break
            print("Please enter y or n")
        now_showing = showing_input == "y"

        if kind == "3D":
            glasses_type = get_text("Glasses type: ", 1, 50)
            film = Film3d(
                film_id, kind, title, movie_type, runtime, audience_score,
                now_showing, glasses_type
            )
        else:
            film = Film(
                film_id, kind, title, movie_type, runtime, audience_score,
                now_showing
            )
        films.append(film)
        print(f"Film added: {format_film(film)}")
    elif choose == 4:
        film_id = get_int("Film id: ", 1, 1000000)
        film = find_film(film_id)
        if film is None:
            print(f"Film id {film_id} was not found.")
            continue

        print(f"Current runtime: {film.get_runtime()} min")
        new_runtime = get_int("New runtime (minutes): ", 1, 1000)
        try:
            film.set_runtime(new_runtime)
        except ValueError as error:
            print(f"Not changed: {error}.")
        else:
            print(f"Runtime changed: {format_film(film)}")
    elif choose == 5:
        film_id = get_int("Film id: ", 1, 1000000)
        film = find_film(film_id)
        if film is None:
            print(f"Film id {film_id} was not found.")
            continue

        print(f"Tickets for {film.film}:")
        film_tickets = [ticket for ticket in tickets if ticket.film_id == film_id]
        if not film_tickets:
            print("No tickets found.")
        else:
            for ticket in film_tickets:
                print(f"Ticket {ticket.ticket}: {ticket}")