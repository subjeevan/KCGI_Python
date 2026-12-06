# Exercise 8 – Text or number
# store the input in variable  and printed its data type before and after conversion
numb=(input("Type a whole Number :"))
print(f"Before : {numb} {type(numb)}")
int_numb=int(numb)
print (f"After : {int_numb} {type(int_numb)}")
print(f"Number plus 8 : {int_numb + 8}")