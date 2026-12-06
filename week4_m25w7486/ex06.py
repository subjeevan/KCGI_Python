# Exercise 6 – Count the vowels (ex06.py)
# Define three variable one to get input then set initial value to count and vowels
word = input("Enter a word: ")
count =0
vowels = "aeiou"    
for letter in word:   # it takes each letter from word and give it to letter
    letter = letter.lower() # convert the letter to lower case
    if letter in vowels:  # letter will be checked inside the vowels variable which is string "a"e"i"o"u"
        count += 1
print(f"The word {word} has {count} vowels.")