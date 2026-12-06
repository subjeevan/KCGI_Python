# Exercise 8 – Unique words (ex08.py)
# 
sentence=input("Type a sentence:")
sentence = sentence.lower()
words = sentence.split()
words=set(words)
print(f"words: {len(words)}")
print(f"unique words: {len(words)}")
print(f"Unique words: {sorted(words)}")