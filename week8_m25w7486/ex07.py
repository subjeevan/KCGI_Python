# Exercise 7 – Visitor counter (ex07.py)
#created counter class with only self init and other two methods
class Counter:
    def __init__(self):
        self.value = 0

    def increment(self):
        self.value += 1

    def reset(self):
        self.value = 0

visitor = int(input("How many visitors came in? "))
counter = Counter() # Creates a Counter object.

for i in range(visitor):    # Increment the counter once for every visitor.
    counter.increment()
    print(f"Counter: {counter.value}")  # Prints the counter value.

counter.reset() # Resets the counter.
print(f"Counter after reset: {counter.value}")  # Prints the counter after reset.

