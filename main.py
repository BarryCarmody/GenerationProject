from cake import Cake, cakes
from order import Order
from menu import Menu
from Access_Control import EMPLOYEES, employee_login, current_session


def begin_purchase(menu: Menu, order: Order , cakes: dict[Cake]):


    for _, cake in cakes.items():
        menu.add_cakes(cake)


    print("---WELCOME TO CAKE & CODE---")
    print("Please select an option below. Options with (E) require employee login")
    print("Display Menu [M] | Order Cake [O] | Cake Details [D] | Review Order [R] | (E) Apply Discount [A] | (E) Add New Cake [N] | (E) Update Stock [U] | Checkout [C]")


    action = input("Enter: ")
    print("")
    while action.lower() != "c":

        if action.lower() == "m":
            menu.display_menu()

        elif action.lower() == "o" or action.lower() == "ol":

            print(f"\nWhat cake would you like to order? [Enter 1 - {len(menu.cakes)} or q to quit]")
            ordered_cake = input("Enter: ")
            print("")

            while ordered_cake.lower() != "q":
                if ordered_cake.isnumeric() and 1 <= int(ordered_cake) <= len(menu.cakes):
                    break
                
                print("This is not a valid input, please enter again. [Enter q to Exit]")
                print(f"What cake would you like to order? [Enter 1 - {len(menu.cakes)} or q to quit]")
                ordered_cake = input("Enter: ")

            if ordered_cake.lower() != "q" and action.lower() == "o":
                order.place(menu.cakes[int(ordered_cake) - 1])

            if ordered_cake.lower() != "q" and action.lower() == 'ol':
                count_ord=order.place_onl_order(menu.cakes[int(ordered_cake) - 1])
                print("Total items added to the cart - ",count_ord)
                order.display_onl_order()
        

        elif action.lower() == "d":
            print(f"What cake would you like to display? [Enter 1 - {len(menu.cakes)} or q to quit]")
            detail_cake = input("Enter: ")
            print("")

            while detail_cake.lower() != "q":
                if detail_cake.isnumeric() and 1 <= int(detail_cake) <= len(menu.cakes):
                    break

                print("This is not a valid Cake, please enter again. [Enter q to Exit]")
                detail_cake = input("Enter: ")

            if detail_cake.lower() != "q":
                menu.cakes[int(detail_cake) - 1].details()



        elif action.lower() == "a":
            if not current_session["is_employee"]:
                employee_login()

            if current_session["is_employee"]:
                print("\nWhat discount should be applied to this order? [Enter percentage as int or q to exit]")
                discount = input("Enter: ")
                print("")

                while discount.lower() != "q":
                    if discount.isnumeric() and 0 <= int(discount) <= 100:
                        break

                    print("\nThis is not a valid discount value, please enter again. [Enter q to Exit]")
                    discount = input("Enter: ")
                    print("")

                if discount.lower() != "q":
                    order.apply_discount(int(discount))

            


        elif action.lower() == "r":
            order.display()

        elif action.lower()  =='n':
            new_cake=menu.add_additional_cakes()
            menu.add_cakes(new_cake)

        elif action.lower() == 'u':
            if not current_session["is_employee"]:
                employee_login()

            if current_session["is_employee"]:

                selected_cake = int(input("Enter your cake number: "))
                cake = menu.cakes[selected_cake - 1]
                print(cake.name)
                cake.change_stock()


        print("")
        print("Please select an option below. Options with (E) require employee login")
        print("Display Menu [M] | Order Cake [O] | Cake Details [D] | Review Order [R] | (E) Apply Discount [A] | (E) Add New Cake [N] | (E) Update Stock [U] | Checkout [C]")
        action = input("Enter: ")
        print("")

    if action.lower() =='c':
        item_get=input("Pick up at shop [PU] or delivery to your place [H]")
    if item_get.lower() == 'pu':
        order.payment(item_get)
        print("We will let you know once your order is ready")
    elif item_get.lower() == 'h':
        order.payment(item_get)
        print("Items will be delivered to you shortly")
    order.save_to_txt()
    print("Thank you for coming to Cake & Code")



begin_purchase(Menu(), Order(), cakes)




