from cake import Cake, cakes
from order import Order
from menu import Menu

def begin_purchase(menu: Menu, order: Order , cakes: dict[Cake]):


    for key, cake in cakes.items():
        menu.add_cakes(cake)


    print("---WELCOME TO CAKE & CODE---")
    print("Please select an option below")
    print("Display Menu [M] | Order Cake [O] | Cake Details [D] | Review Order [R] | Apply Discount [A] | Checkout [C]")


    action = input("Enter: ")
    while action.lower() != "c":

        if action.lower() == "m":
            menu.display_menu()

        elif action.lower() == "o":

            print("What cake would you like to order? [Enter 1 - 5 or q to quit]")
            ordered_cake = input("Enter: ")

            while ordered_cake.lower() != "q":
                if ordered_cake.isnumeric() and 1 <= int(ordered_cake) <= 6:
                    break

                print("This is not a valid input, please enter again. [Enter q to Exit]")
                print("What cake would you like to order? [Enter 1 - 5 or q to quit]")
                ordered_cake = input("Enter: ")

            if ordered_cake.lower() != "q":
                order.place(menu.cakes[int(ordered_cake) - 1])

        

        elif action.lower() == "d":
            print("What cake would you like to order? [Enter 1 - 5 or q to quit]")
            detail_cake = input("Enter: ")

            while detail_cake.lower() != "q":
                if detail_cake.isnumeric() and 1 <= int(detail_cake) <= 6:
                    break

                print("This is not a valid Cake, please enter again. [Enter q to Exit]")
                detail_cake = input("Enter: ")

            if detail_cake.lower() != "q":
                menu.cakes[int(detail_cake) - 1].details()

        elif action.lower() == "a":
            print("What discount should be applied? [Enter percentage as int or q to exit]")
            discount = input("Enter: ")

            while discount.lower() != "q":
                if discount.isnumeric() and 0 <= int(discount) <= 100:
                    break

                print("This is not a valid discount value, please enter again. [Enter q to Exit]")
                discount = input("Enter: ")

            if discount.lower() != "q":
                order.apply_discount(int(discount))


        elif action.lower() == "r":
            order.display()

        #added by Eswari
        elif action.lower()  =='e':
            new_cake=menu.add_additional_cakes()
            menu.add_cakes(new_cake)
        #done
            
        print("Please select an option below")
        print("Display Menu [M] | Order Cake [O] | Cake Details [D] | Review Order [R] | Apply Discount [A] | Checkout [C] | additional [e]")
        action = input("Enter: ")

    order.save_to_txt()
    print("Thank you for coming to Cake & Code")



begin_purchase(Menu(), Order(), cakes)




