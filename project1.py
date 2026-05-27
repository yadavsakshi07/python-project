# restaurant Menu

menu = {
    'Pizza': 99,
    'Burger': 79,
    'Coffee': 149,
    'Salad': 59,
    'Pasta' : 79
}

# Greet
print("Welcome to apna Restaurant")
print("Pizza: Rs99\nBurger: Rs79\nCoffee: Rs149\nSalad: Rs59\nPasta :79")

order_total = 0

name=input("Enter your name :")
item_1 = input("Enter the name of item you want to order = ")
if item_1 in menu:
    order_total += menu[item_1]
    print(f"Ordered item {item_1} has been added to your order")

else:
    print(f"Ordered item {item_1} is not avaliable yet!")

another_order = input("Do you want to add another item? (Yes/No)")
if another_order == "Yes":
    item_2 = input("Enter the name of second item = ")
    if item_2 in menu:
        order_total += menu[item_2]
        print(f"Item {item_2} has been added to order ")
    else:
        print(f"Ordered item {item_2} is not avaliable!")
    
print(f"The total amount of item to pay is {order_total}")
