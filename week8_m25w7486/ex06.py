# Exercise 6 – Playlist (ex06.py)
# Created the Song class and method init and str
class Song:
    def __init__(self, title, artist, seconds):
        self.title = title
        self.artist = artist
        self.seconds = seconds

    def __str__(self):
        return f"{self.title} by {self.artist} - {self.seconds} seconds"


# Created a list of three Song objects.
songs = [
    Song("Blue Sky", "Mika", 215),
    Song("Night Train", "Ken", 187),
    Song("Hello Kyoto", "Aya", 242)
]

# this prints every song with a number using enumerator
for number, song in enumerate(songs, start=1):
    print(f"{number}. {song}")

# Calculate the total duration.
total_seconds = 0

for song in songs:
    total_seconds += song.seconds

# Convert total seconds into minutes and seconds.
minutes = total_seconds // 60
seconds = total_seconds % 60

print(f"Total: {minutes} minutes {seconds} seconds")
