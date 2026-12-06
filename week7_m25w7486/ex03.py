# Exercise 3 – Numbered city list(ex03.py)
# We created the list then using enumerator we printed the number and city name and later asked user to choose the number and printed the indexed value
cities=["Kyoto", "Osaka", "Nara", "Kobe"]
print( "Day trip cities:")
for no,city in enumerate(cities,start=1):
    print(f"{no}. {city}")
select=int(input("Choose a city (1-4):"))
if select==1:
    print(f"You chose {cities[0]}")
elif select==2:
    print(f"You chose {cities[1]}")
elif select==3:
    print(f"You chose {cities[2]}")
elif select==4:
    print(f"You chose {cities[3]}")