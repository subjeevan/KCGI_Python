# Exercise 7 – Count vowels (ex07.py)
# fucntion will first initialize the count to 0 then uses for loop to check the word got as paremeter and run the for loop
# which lowers words and pass one bye one char to check if its inside the vowel if it matches then it increment the count and returns the total
def count_vowels(word):
    count=0
    vowel=("aeiou")
    for char in word.lower():
        if char in vowel:
            count += 1
    return count


fword=input("First word: ")
sword=input("Second word: ")
ret1=count_vowels(fword)
ret2=count_vowels(sword)
print(f"{fword} has {ret1} vowels. ")
print(f"{sword} has {ret2} vowels. ")
print(f"Together : {ret1+ret2} vowels.")
