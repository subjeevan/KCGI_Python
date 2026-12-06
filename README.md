# Starlight Cinema

A cinema that shows new and old films.

## Your classes

- **Main class:** `Film` — one Film object = one row of `items.csv`.
- **Special class:** `Film3D` — a child class of `Film` (inheritance) with one extra attribute `glasses_type`.
- **Record class:** `Ticket` — one row of `records.csv`. It points to one Film with `film_id`.

## Role table

The project instructions use **role words**. This table tells you the real name of each role in your project. The examples come from row 1 of `items.csv` and row 1 of `records.csv`.

| Role word | Your name in Python | Type | Rules | Example from row 1 |
|---|---|---|---|---|
| main class | `Film` | class | — | — |
| id attribute | `film_id` | int | unique, starts at 1 | `1` |
| name attribute | `film_title` | str | 2–40 characters | `"Little Cloud"` |
| category attribute | `movie_type` | str | one of: `"Action"`, `"Comedy"`, `"Animation"`, `"Drama"`, `"Documentary"` | `"Animation"` |
| amount attribute | `runtime_min` | int | 70 to 180 (minutes); from Week 9 encapsulated: `_runtime_min`, `get_runtime_min()`, `set_runtime_min(new_runtime_min)` | `84` |
| rating attribute | `audience_score` | float | 1.0 to 5.0 | `3.2` |
| flag attribute | `now_showing` | bool | `True` = Now showing, `False` = Coming soon | `True` |
| special class | `Film3D` | class (child of `Film`) | `kind` column in `items.csv` is `"3d"` (normal items: `"item"`) | `"3d"` |
| extra attribute | `glasses_type` | str | only in `Film3D`; one of `"Basic"`, `"Premium"`, `"Kids"`; empty in `items.csv` for normal items | `"Premium"` |
| record class | `Ticket` | class | — | — |
| record id | `ticket_id` | int | unique, starts at 1 | `1` |
| reference attribute | `film_id` | int | must be the `film_id` of an existing Film | `1` |
| person attribute | `viewer_name` | str | 2–40 characters | `"Sakura Lim"` |
| count attribute | `seats` | int | 1 to 6 | `6` |
| date attribute | `show_date` | str | `"YYYY-MM-DD"` (10 characters, two `-`) | `"2027-01-25"` |
| note attribute | `note` | str | optional (can be `""`), max 100 characters | `"Need wheelchair space"` |

## Files and names

- Items file: `data/items.csv` — 20 rows. Header: `film_id,kind,film_title,movie_type,runtime_min,audience_score,now_showing,glasses_type`
- Records file: `data/records.csv` — 6 rows. Header: `ticket_id,film_id,viewer_name,seats,show_date,note`
- Database (Increment 2): `cinema.db`
- SQL tables (Increment 2): `films` (main items) and `tickets` (records)

Your project folder: `py-project-<student_id>` (example: `py-project-m24w12345`).

## How to use this in each increment

1. **Increment 0 (Week 9):** type the first 5 rows of `items.csv` (row 1 is a special item: class `Film3D`) and the first 2 rows of `records.csv` into `main.py` by hand, as objects.
2. **Increment 1 (Week 11):** copy `items.csv` and `records.csv` into the folder `data/` inside your project folder. Every value in a CSV file is text: use `int()`, `float()` and `== "True"` to convert it.
3. **Increment 2 (Week 12):** create the database `cinema.db` with the tables `films` and `tickets`. Import the CSV files when the tables are empty.
