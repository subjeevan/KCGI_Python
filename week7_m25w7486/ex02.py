# Exercise 2 – Shopping list (ex02.py)
# we create the list and add the item using append at the end and remove the item using remove only if that exist inside the list
list=["milk", "bread", "eggs"]
print(f"Shopping List: {list}")
add=input("Item to add: ")
list.append(add)
print(f"Shopping List: {list}")
remove=input("Item to remove: ")
if remove in list:
    list.remove(remove)
else:
    print(f"{remove} is not in the list")
print(f"Shopping List: {list}")
print(f"Items : {len(list)}")