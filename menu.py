

from cake import Cake

class Menu:
    def __init__(self):
        self.cakes=[]
        self.i=1
        self.i=1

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
