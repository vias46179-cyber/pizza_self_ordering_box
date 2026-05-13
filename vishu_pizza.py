z=input(f"Welcome to the Vishu Pizza store\nWhich pizza size do you want to order?\nType s for Small\nType m for medium\nType l for large\n")
small_pizza = 100
medium_pizza = 200
large_pizza = 300
small_pepperoni = 30
large_pepperoni = 50
extra_cheese = 20
if z == "s" or z == "s" :
    q=input("This is small sized pizza you have ordered.\n do you want pepperoni or cheese ?type p for pepproni and c for cheese\n")
    if q == "p" or q == "P" :
        r = input(f"Great you just added some pepperoni as your Pizza toppings?\nSo you can pay either through cash or online {small_pizza+small_pepperoni}\n ")
    elif q == "c" or q == "C" :
        print(f"Great you have added cheese to your Pizza\n You can pay a total of Rs. {small_pizza+extra_cheese} either pay online or through Cash")
    elif q == "pc" or q == "PC" :
        print(f"Great You need to pay only Rs. {small_pizza+small_pepperoni+extra_cheese} ")

elif z == "m" or z == "M" :
    q = input("This is medium sized pizza you have ordered.\n Do you want pepperoni or cheese? Type p for pepporoni and c for cheese\n ")
    if q == "p" or q == "P" :
        input(f"Great you have added some pepperoni .Your total cost will be {medium_pizza+large_pepperoni} \n ")
    elif q == "c" or q == "C" :
        print(f"Great you have just ordered Cheese along with your medium sized pizza\nYou can pay {medium_pizza+extra_cheese} either pay online or through Cash")
    elif q == "pc" or q == "PC" :
        print(f"Great You need to pay {medium_pizza+large_pepperoni+extra_cheese} ")

elif z == "l" or z == "L" :
    q = input("this is a large sized pizza you have ordered.\n Do you want pepperoni ? Type p if yes also type c for Cheese\n ")
    if q == "p" or q == "P" :
        print(f"Great you have ordered pizza along with Pepperoni\n you can pay {large_pizza+large_pepperoni} Rs. ")
    elif q == "c" or q == "C" :
        print(f"Great you have ordered Pizza along with cheese \n You may pay through card or cash a total of {large_pizza+extra_cheese} ")
    elif q == "pc" or q == "PC" :
        print(f"Great You need to pay {large_pizza+large_pepperoni + extra_cheese} ")

# Press Shift+F10 to execute it or replace it with your code
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.


#def print_hi(name):
    # Use a breakpoint in the code line below to debug your script.
    #print(f'Hi, {name}')  # Press Ctrl+F8 to toggle the breakpoint.


# Press the green butt

# See PyCharm help at https://www.jetbrains.com/help/pycharm/
