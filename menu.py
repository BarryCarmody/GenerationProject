
from cake import Cake

class Menu:
    def __init__(self):
        self.cakes=[]
        self.i=1

    #Method to add cakes in a list
    def add_cakes(self,cake):
        self.cakes.append(cake)
        # print("Testing:",self.cakes)

    def display_menu(self):

        print("-----Cake Shop Menu-----")
        
        for item in self.cakes:
            print(str(self.i) +". Cake name: "+item.name)
            print("Price: ", item.price)
            print("Description: ",item.description)
            print("----------------")
            self.i+=1

    # def view_add_details(self):
    #     print("Additional details of ",self.cakes.,":")
    #     print("-----------------------------------")
    #     print("Ingredients list: ",self.cakes[2])
    #     print("Size: ",self.cakes[5])
    #     print("No. of cakes available: ",self.cakes[3])





#cake1 = Cake("Chocolate Cake", 28,)  #ask this is in main?
#menu=Menu()                         #put in main class,call it after creating object for cake   
#menu.add_cakes(chocolate)              #put in main class
#menu.add_cakes(vanilla)
#menu.add_cakes(black_forest)
#menu.add_cakes(sponge)
#menu.add_cakes(cheesecake)
#menu.display_menu()


    