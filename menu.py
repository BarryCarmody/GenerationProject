

from cake import Cake

class Menu:
    def __init__(self):
        self.cakes=[]
        self.i=1
        self.ing_list=[]

    #Method to add cakes in a list
    def add_cakes(self,cake):
        self.cakes.append(cake)

    def display_menu(self):

        print("-----Cake Shop Menu-----")
        
        for item in self.cakes:
            print(str(self.i)+". Cake name: "+item.name)
            print("Price: ",item.price)
            print("Description: ",item.description)
            print("----------------")
            self.i+=1
        self.i=1


    def add_additional_cakes(self):
        print("Enter the cake details that you want to add")
        print("-------------------------------------------")
        name=str(input("Enter the cake name: "))
        price=float(input("Enter the price: "))
        description=str(input("Enter the description: "))
        stock=int(input("No. of cakes available?: "))
        size=str(input("Enter the size: "))
        ing_cnt=int(input("Enter number of ingredients: "))
        x=0
        for x in range(ing_cnt):
            ing_item=input("Provide ingredient: ")
            self.ing_list.append(ing_item)
        new_cake=Cake(name,price,self.ing_list,stock,description,size)
        print("-------------------------------------------------")
        print("New_cake ("+name+") has been added to the menu")
        print("-------------------------------------------------")
        return new_cake