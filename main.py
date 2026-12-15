from cake import Cake
from order import Order
from menu import Menu

def begin_purchase(menu: Menu, order: Order):

    cakeList = []


    print("---WELCOME TO CAKE & CODE---")
    print("Please select an option below")
    print("Display Menu [M] | Order Cake [O] | Cake Details [D] | Review Order [R] | Checkout [C]")


    action = input("Enter: ")
    while action != "c":

        if action.lower() == "m":
            menu.display()

        elif action.lower() == "o":

            print("What cake would you like to order? [Enter 1 - 6 or q to quit]")
            ordered_cake = input("Enter: ")

            while ordered_cake.lower() != "q":
                if ordered_cake.isnumeric() and 1 <= int(ordered_cake) <= 6:
                    break

                print("This is not a valid input, please enter again. [Enter q to Exit]")
                print("What cake would you like to order? [Enter 1 - 6 or q to quit]")
                input("Enter: ")

            if ordered_cake != "q":
                order.place(cakeList[ordered_cake])

        

        elif action.lower() == "d":
            print("What cake would you like to order? [Enter 1 - 6 or q to quit]")
            detail_cake = input("Enter: ")

            while detail_cake.lower() != "q":
                if detail_cake.lower() in cakeList:
                    break

                print("This is not a valid Cake, please enter again. [Enter q to Exit]")
                input("Enter: ")

            if detail_cake != "q":
                cakeList[ordered_cake].details()


        elif action.lower() == "r":
            order.display()

        print("Please select an option below")
        print("Display Menu [M] | Order Cake [O] | Cake Details [D] | Review Order [R] | Checkout [C]")
        input("Enter: ")

    print("Checkout!!!")





