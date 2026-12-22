import csv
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
# it is needed to convert object into dictionaryu so that dictwriter can write. it is used inside 
#save_items or records
    def to_row(self):   
        return {
            "film_id": self.film_id,
            "kind": self.kind,
            "film_title": self.film_title,
            "movie_type": self.movie_type,
            "runtime_min": self._runtime_min,
            "audience_score": self.audience_score,
            "now_showing": self.now_showing,
            "glasses_type": ""
        }


class Film3d(Film):
    def __init__(self,film_id,kind,film_title,movie_type,runtime_min,audience_score,now_showing,glasses_type):
        super().__init__(film_id,kind,film_title,movie_type,runtime_min,audience_score,now_showing)
        self.glasses_type=glasses_type

    def to_row(self):
        row= super().to_row()
        row["glasses_type"]= self.glasses_type
        return row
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

    def to_row(self):   #this will return the dictionary form when called
        return{
            "ticket_id": self.ticket_id,
            "film_id": self.film_id,
            "viewer_name": self.viewer_name,
            "seats": self.seats,
            "show_date": self.show_date,
            "note": self.note,
        }