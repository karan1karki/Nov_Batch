'''
if
else
elif
nested if statement
'''
n = 37
# if n == 10: # run through condition base
#     print("I am capable to drink water") # false -> not printing
# elif n >= 20:
#     print ("I am capable to drink 2 bottles of water") # true -> printing
# else : # run without condition but if statement will be false then it will be run
#     print("I am not capable to drink water") # true -> printing

'''
in if and elif any condition will be true then it will execute
otherwize else statement will execute 
'''
# if n >= 20 :
#     if n > 30:
#         print("I am capable of drinking 3 bottles of water")
#     print("I am capable of drinking 2 bottles of water")
# else:
#     if n >= 10 :
#         print("I am capable to drink a bottle of water")
#     print("I am not capable to drink a bottle of water")

# if n%2 == 0 :
#     print("The value of N is EVEN")
# else:
#     print("The value of N is ODD")

# college_1 = "ABC college"
# college_2 = "XYZ college"
# dress = "ABC college"
# if college_1 == dress :
#     print("Are you from the ABC college? ")
#     output = input("")
#     if output.lower() == "yes":
#         print("What is the fee plan of this college? ")
#     else:
#         print("Thank you very much")
# else:
#     print("Are you from XYZ college? ")

'''
Resturant plan -> list of items in the menu and make the menu items in the dictionary
format using the items name and price of the food and if table 1 order from the menu
then throwing back the result as fodd is cooking after the food cooked then displaying
result as food is under the table
'''
food_items = {
    "momo" : 150,
    "chowmin" : 120,
    "burger" : 200,
    "tea" : 50,
    "milk_tea" : 70 
}
list_of_items = list(food_items.keys())
print("Mennus are = ",list_of_items)
users_pickup = input("Enter the food items you like from the menu: ")
if users_pickup == list_of_items[0]:
    print("You have choosen our delicious momo")
elif users_pickup == list_of_items[1]:
    asking = input("Do you like to have veg chowmin or chicken chowmin? ")
    if asking.lower() == "veg":
        print("Your veg chowmin is going to be created")
    elif asking.lower() == "chicken":
        print("Your chicken chowmin is going to be ready")
    else:
        print("No more option except veg chowmin and chicken chowmin")
else:
    print("We don't have such type of food items")
