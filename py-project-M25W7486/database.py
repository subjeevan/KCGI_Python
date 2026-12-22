# This files is used conect to sqlite database related 
import csv
from pathlib import Path
from models import Film, Film3d, Ticket
import sqlite3
DATA_DIR = Path(__file__).resolve().parent # Absolute path to the folder containing storage.py saves in datadir
# print (DATA_DIR)
itemscsvfile = DATA_DIR / "data/items.csv"  # This adds relative parts to make the full CSV path
ticketscsvfile = DATA_DIR / "data/records.csv"
db_file=DATA_DIR / "cinema.db"
films = []      #films = [film1, film2, film3]
tickets = []
def connect():
    connection=sqlite3.connect(db_file)
    cursor=connection.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS items(
    film_id INTEGER PRIMARY KEY AUTOINCREMENT,
    kind TEXT,
    film_title TEXT,
    movie_type TEXT,
    runtime_min INTEGER,
    audience_score REAL,
    now_showing TEXT,
    glasses_type TEXT
    )
    """)

    with itemscsvfile.open("r", newline="", encoding="utf-8") as file:  # this reads the items csv file
        reader=csv.DictReader(file) # saves the data in reader
        for row in reader:
            cursor.execute(
    """
    INSERT OR REPLACE INTO items(
    ilm_id, kind, film_title, movie_type,runtime_min, audience_score, now_showing, glasses_type)
    VALUES(?, ?, ?, ?, ?, ?, ?, ?)
    """(
            
    )

            )

