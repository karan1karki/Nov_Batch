'''
Resturant plan -> list of items in the menu and make the menu items in the dictionary
format using the items name and price of the food and if table 1 order from the menu
then throwing back the result as food is cooking after the food cooked then displaying
result as food is under the table
phase 0 -> now calculating the total bill from what the order are being choosen
'''
food_items = {
    "momo" : 150,
    "chowmin" : 120,
    "burger" : 200,
    "tea" : 50,
    "milk_tea" : 70 
}
list_of_items = list(food_items.keys())
order = input("What do you like to have from the menus: ")
if order.lower() in list_of_items:
    if order in food_items:
        bill = food_items[order]
    print(order,"is cooking.")
    timer = 5
    order_cooked = 0
    if order_cooked == timer:
        print(f"{order} is delivering onto the table")
    else:
        print("Wait for few second the order is cooking")
        order_cooked += 5 # order_coocked = order_cooked + 5
        if order_cooked == timer :
            print(f"{order} is ready")
            print("Your total bill amount is ", bill)
            payment = input("Did you pay?(yes/no) ")
            if payment.lower() == "yes":
                print("Thanks for visiting our resturant")
            else:
                print("Please make sure the payment procedure success")

else:
    print(order,"!!No such tyoe of items in menu")
