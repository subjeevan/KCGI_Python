# Exercise 6 – Phone book (ex06.py)
# Created a dictionary and printed lenth of dictonary then asked for whose number, if name is there then it displays else give message not found
phone_book = {
    "Aiko": "090-1234-5678",
    "Ben": "080-2222-3333",
    "Chen": "070-4444-5555",
    "Dara": "090-6666-7777"
}
print(f"The phone book has {len(phone_book)} names.")
name = input("Whose number? ").title()
number = phone_book.get(name, "not found")      #if name found then return else says not found
if number == "not found":
    print(f"Sorry, {name} is not in the phone book.")
else:
    print(f"{name}: {number}")
