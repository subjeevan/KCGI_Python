import csv
from models import Film, Film3d, Ticket
csvfile="./data/items.csv"

films = []
tickets = []
def load_items():
    try:
        with open(csvfile,"r",newline="",encoding="utf-8") as file:
            data= csv.DictReader(file)
            for row in data:
                film_id=row["film_id"]
                kind=row["kind"]
                film_title=row["film_title"]
                movie_type=row["movie_type"]
                runtime_min=int(row["runtime_min"])
                audience_score=float(row["audience_score"])
                now_showing=row["now_showing"].lower()=="true"
                if kind=="3D":
                    glasses_type=row["glasses_type"]
                    film=Film3d(film_id,kind,film_title,movie_type,runtime_min,audience_score,now_showing,glasses_type)
                else:
                    film=Film(film_id,kind,film_title,movie_type,runtime_min,audience_score,now_showing)
                films.append(film)
    except FileNotFoundError:
        print(f"{csvfile}not found. Starting with no items.")  
def load_records():
    try:
        with open(csvfile,"r",newline="",encoding="utf-8") as file:
            data= csv.DictReader(file)
            for row in data:
                ticket_id=row["ticket_id"]
                film_id=row["film_id"]
                viewer_name=row["viewer_name"]
            seats=int(row["seats"])
            show_date=row["show_date"]
            note=row["note"]
            ticket=Ticket(ticket_id,film_id,viewer_name,seats,show_date,note)
            tickets.append(ticket)
    except FileNotFoundError:
        print(f"{csvfile}not found. Starting with no records.")  

def save_items(items):
    with open(csvfile,"w",newline="",encoding="utf-8") as file:
        fieldnames=["film_id","kind","film_title","movie_type","runtime_min","audience_score","now_showing","glasses_type"]
        writer=csv.DictWriter(file,fieldnames=fieldnames)
        writer.writeheader()
        for item in items:
            if isinstance(item,Film3d):
                writer.writerow({"film_id":item.film_id,"kind":item.kind,"film_title":item.film_title,"movie_type":item.movie_type,"runtime_min":item._runtime_min,"audience_score":item.audience_score,"now_showing":item.now_showing,"glasses_type":item.glasses_type})
            else:
                writer.writerow({"film_id":item.film_id,"kind":item.kind,"film_title":item.film_title,"movie_type":item.movie_type,"runtime_min":item._runtime_min,"audience_score":item.audience_score,"now_showing":item.now_showing})

def save_records(records):
    with open(csvfile,"w",newline="",encoding="utf-8") as file:
        fieldnames=["ticket_id","film_id","viewer_name","seats","show_date","note"]
        writer=csv.DictWriter(file,fieldnames=fieldnames)
        writer.writeheader()
        for record in records:
            writer.writerow({"ticket_id":record.ticket_id,"film_id":record.film_id,"viewer_name":record.viewer_name,"seats":record.seats,"show_date":record.show_date,"note":record.note})

# load_items()
# for film in films:
#     print(film)
# print(films[0].film_title)