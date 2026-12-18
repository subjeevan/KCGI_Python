# Increment 0 – Starlight Cinema.# Increment 0 – Starlight Cinema.
from ast import main
from models import Film, Film3d, Ticket
from helpers import get_int, get_date
from storage import films, tickets
def main():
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

if __name__== "__main__":
    main()