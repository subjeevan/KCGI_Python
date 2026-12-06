# # Name: SUBEDI JEEVAN    Student ID: M25W7486
# #  Part 1 – Welcome
# # this code will print the heading and then get the input from user for noplate it will change it to uppercase and minutes will be saved as integer
# print("=== Sakura Parking ===")   
# noplate=input("Number plate: ").upper() 
# parkd=int(input("Minutes parked: "))
# print(f"Car {noplate} parked for {parkd} minutes.")

# #   Part 2 – Hours and minutes     
# #  calculate the hour and minute and prints it                           
# h=parkd // 60
# m=parkd % 60
# print(f"Time: {h} h {m} min")

# #   Part 3 – The fee
# # it will check the fee according to the instruction using if elif else and then print the fee according to minute
# fee=0       
# if parkd<=30 :
#     fee=0
# elif parkd <=120 :
#     fee= 400
# elif parkd <= 300:
#     fee =900
# else:
#     fee = 1500
# print(f"Fee: {fee} yen")
# discount=0

# #   Part 4 – Shop stamps
# # it will take input from user for stamp and save it as integer and will use try except to handle invalid input and nested if to handle the discount amount
# try:
#     stamp=int(input("Shop stamps (100 yen off each):"))
#     if stamp <= 0:
#         discount=0
#     else:  
#         discount=stamp * 100
#         if fee ==0:
#             discount=0
#         elif discount >= fee:
#             discount = fee
#         else :
#             print(f"discount is {discount}")        
# except ValueError:
#     print("That is not a number. No stamps counted.")
# print(f"Discount :{discount} yen")
# pay=fee-discount
# print(f"To pay : {pay} yen")

#   Part 5 – Ask again until the minutes are valid
# the while will keep on asking user for valid input until the minute is valid and also show error 
print("=== Sakura Parking ===")
noplate=input("Number plate: ").upper()
while True: 
    try :
        parkd=int(input("Minutes parked: "))
        if parkd >=1 and parkd <=1440 :
                break
        else:
            print("Please enter minutes from 1 to 1440.")

    except ValueError:
        print("Please enter a whole number.")
print(f"Car {noplate} parked for {parkd} minutes.")
h=parkd // 60
m=parkd % 60
time=(f"Time: {h} h {m} min")
fee=0       
if parkd<=30 :
    fee=0
elif parkd <=120 :
    fee= 400
elif parkd <= 300:
    fee =900
else:
    fee = 1500
print(f"Fee: {fee} yen")
discount=0
try:
    stamp=int(input("Shop stamps (100 yen off each):"))
    if stamp <= 0:
        discount=0
    else:  
        discount=stamp * 100
        if fee ==0:
            discount=0
        elif discount >= fee:
            discount = fee
        else :
            print(f"discount is {discount}")        
except ValueError:
    print("That is not a number. No stamps counted.")
print(f"Discount :{discount} yen")
pay=fee-discount
print(f"To pay : {pay} yen")


#   Part 6 – Pay at the machine
# added  accumulator store and handled the money to be specific to 100 500 and 1000 
paid=0
count=0
if pay>0:
    while paid <= pay :
                
                money=int(input("Insert money (100, 500 or 1000):"))
                if money ==100 or money == 500 or money == 1000:
                    paid= paid + money
                    count +=1
                    print(f"Paid so far: {paid} yen")
                                    
                else:
                    print("This machine takes only 100, 500 or 1000 yen.")

#   Part 7 – The receipt  
# printed all the above variables data
change = pay - paid                                                              
print("=" * 30)
print(f"Receipt") 
print (f"Car : {noplate} ")
print (f"{time}")
print (f"Fee : {fee} yen")
print (f"Discount : {discount} yen")
print (f"To pay : {pay} yen")
print (f"Paid : {paid} yen ({count} coins/notes)")
print (f"Change : {change}")
print("=" * 30)
print("Have a safe drive!")
