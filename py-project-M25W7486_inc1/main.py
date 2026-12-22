# Increment 0 – Starlight Cinema.
# this shows menu and allow user to choose -> it will call helper functions
# to get input and validate it.
from models import Film, Film3d, Ticket
from helpers import get_int, get_float, get_text, get_date
import storage
def main():
    storage.load_items()  #calls the load_items function then open csv and object using class and appends everything to films list.
    storage.load_records()
    items=storage.films
    records=storage.tickets
    # print(len(items))   #items is list so we can use len to get the length of list
    # icount=0
    # rcount=0
    # for item in items:
    #     icount +=1
    #     # print(item)
    # for record in records:
    #     rcount +=1
    #     print(record)
    print(f"\n Loaded {len(items)} items and {len(records)} records")
    while True:
        print (f""" 
    {3*"="} Starlight Cinema {3*"="}
    1. List all items   
    2. Show by id
    3. Add an item
    4. Change the runtime of an item
    5. List the records of an item
    6. Add Record
    7. Search by name 
    8. Filter by category
    0. Quit
    """)
        choose=get_int("Choose: ", 0,5)
        if choose==0:
            break
        elif choose==1:
            for film in storage.films:
                print (film)
        elif choose==2:
            length=len(storage.films)
            id = get_int("Item id to show details: ",1,length)     
            film = storage.films[id-1]
            print(film)  
        elif choose==3:
            print("Work in progress...")
            
        elif choose==4:
            length=len(storage.films)
            id=get_int("Item id to change runtime: ",1,length)
            film = storage.films[id-1]
            print(f"Current runtime: {film.get_runtime()}")
            try :
                new=int(input("Enter new runtime (70-180 minutes): "))
                film.set_runtime(new)
                print(f"New runtime: {film.get_runtime()}") # saves this in memory
                storage.save_items(film)       # takes st 
            except ValueError as e:
                print(f"Error: {e}")
        elif choose==5:
            for ticket in storage.tickets:
                print(ticket)
        elif choose==6:
            print("Add Record coming soon")
        elif choose==7:
            print("SEARCH BY NAME")
        elif choose==8:
            print("FILTER BY CATEGORY")
        elif choose==0:
            break
    print("Goodbye!")

if __name__== "__main__":
    main()