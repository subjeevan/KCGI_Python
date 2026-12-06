# Increment 0 – Starlight Cinema.
class Film:
    def __init__(self,film_id,kind,film_title,movie_type,runtime_min,audience_score,now_showing):
        self.film_id=film_id
        self.kind=kind
        self.film=film_title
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
        return self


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

number=get_int("enter number",1,4)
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

# number=get_float("enter number",1,4)
# print(number)

def get_text(prompt,min_len,max_len):
    while True:
            text=input(prompt).strip()
            if len(text) < min_len or len(text) >max_len:
                print("please enter text like YYYY-MM-DD ")
            else:
                return text


# text=get_text("Enter Text", 1,10)
# print(text)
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
4. Change the amount
5. List the records of an item
0. Quit
""")
    
while True:
    choose=get_int("Choose: ", 0,5)
    if choose==0:
        break
    elif choose==1:
        print("you choose Liste all item")