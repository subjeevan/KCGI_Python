import csv
from pathlib import Path
from models import Film, Film3d, Ticket
# Here we define the csv file path as variable and first create empty lists for films and tickets. 
# itemscsvfile="./data/items.csv" # this is relative path and doesnt work if we run programm from diffeernt location
DATA_DIR = Path(__file__).resolve().parent # Absolute path to the folder containing storage.py saves in datadir
# print (DATA_DIR)
itemscsvfile = DATA_DIR / "data/items.csv"  # This adds relative parts to make the full CSV path
ticketscsvfile = DATA_DIR / "data/records.csv"
films = []      #films = [film1, film2, film3]
tickets = []
# when Load items is called, it reads from the CSV file into the films list
def load_items():
    try:
        with open(itemscsvfile,"r",newline="",encoding="utf-8") as file:
            data= csv.DictReader(file)  #reads each csv row and takes all as string
            for row in data:    # one by one data is loaded in row and below we change datatype to appropirate one
                film_id=int(row["film_id"]) #
                kind=row["kind"]
                film_title=row["film_title"]
                movie_type=row["movie_type"]
                runtime_min=int(row["runtime_min"]) # change data type to integer
                audience_score=float(row["audience_score"])
                now_showing=row["now_showing"].lower()=="true"
                if kind.lower()=="3d":
                    glasses_type=row["glasses_type"]
                    film=Film3d(film_id,kind,film_title,movie_type,runtime_min,audience_score,now_showing,glasses_type)
                else:
                    film=Film(film_id,kind,film_title,movie_type,runtime_min,audience_score,now_showing)
                films.append(film)  
    except FileNotFoundError:
        print(f"{itemscsvfile} not found. Starting with no items.")  
def load_records():
    try:
        with open(ticketscsvfile,"r",newline="",encoding="utf-8") as file:
            data= csv.DictReader(file)
            for row in data:
                ticket_id=int(row["ticket_id"])
                film_id=int(row["film_id"])
                viewer_name=row["viewer_name"]
                seats=int(row["seats"])
                show_date=row["show_date"]
                note=row["note"]
                ticket=Ticket(ticket_id,film_id,viewer_name,seats,show_date,note)
                tickets.append(ticket)
    except FileNotFoundError:
        print(f"{ticketscsvfile} not found. Starting with no records.")  

def save_items(items):
    with open(itemscsvfile,"w",newline="",encoding="utf-8") as file:
        fieldnames=["film_id","kind","film_title","movie_type","runtime_min","audience_score","now_showing","glasses_type"]
        writer=csv.DictWriter(file, fieldnames) # it configure the write object with destination and the column name
        writer.writeheader() # Its creates header
        for item in items:      #data received as argument in items passed one by one to item
            writer.writerow(item.to_row())      #takes films[0] and write

def save_records(records):
    with open(ticketscsvfile,"w",newline="",encoding="utf-8") as file:
        fieldnames=["ticket_id","film_id","viewer_name","seats","show_date","note"]
        writer=csv.DictWriter(file,fieldnames=fieldnames)
        writer.writeheader()
        for record in records:
            writer.writerow(record.to_row())

# load_items()
# for film in films:
#     print(film)

# load_items()
