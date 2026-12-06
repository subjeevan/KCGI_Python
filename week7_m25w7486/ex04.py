# Exercise 4 – Price statistics (ex04.py)
# we created emptly list then added the value using range 5 times then used sum,min,max and calculated average and printed the same
list=[]
for i in range(5):
    add=int(input(f"Price {i+1}: "))
    list.append(add)
print(f"Prices: {list}")
print(f"Total = {sum(list)} yen")
print(f"Cheapest = {min(list)} yen")
print(f"Most Expensive = {max(list)} yen")
count=len(list)
average=sum(list)/count
print(f"Average = {average:.2f} yen")

