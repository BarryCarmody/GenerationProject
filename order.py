class Order:
    def __init__(self):
        self.items = []
        self.discount = 0  # percent
        self.online_items=[]
        self.cnt=0
        self.total_cnt=0
        self.delivery_fee=0

    def place(self, cake):
        self.items.append(cake)
        print("Added:", cake.name)

    def total(self):
        total = 0
        for cake in self.items:
            total += cake.price
        return float(total - total * self.discount / 100)

    def apply_discount(self, percent):
        self.discount = percent
        print("Discount applied:", percent, "%")

    def display(self):
        print("\n--- Your Order ---")
        for cake in self.items:
            print(cake.name, "- €" + str(cake.price))

        if self.discount > 0:
            print(f"Discount {self.discount}%")
        print("Total: €" + str(round(self.total(), 2)))

    def save_to_txt(self):
        file = open("order.txt", "w")
        for cake in self.items:
            file.write(cake.name + " - €" + str(cake.price) + "\n")
        if self.discount > 0:
            file.write(f"Discount {self.discount}%")
        file.write("Total: €" + str(round(self.total(), 2)) + "\n")
        file.close()
        print("Order saved to order.txt")

#Online order functionalies
    def place_onl_order(self,cake):
        self.online_items.append(cake)
        self.cnt+=1
        print("----Items added to the cart---")
        self.total_cnt =self.cnt
        return self.total_cnt      #to print how many items are added ,need loop?

    def display_onl_order(self):  
        print("\n--- Your Order ---") 
        for cake in self.online_items:
            print(cake.name, "- €" + str(cake.price))
        

    def payment(self,item_get):
        self.total_price = 0
        for cake in self.online_items:
            self.total_price += cake.price
        if item_get.lower() == 'h':
            self.delivery_fee +=2
            self.total_price +=self.delivery_fee
        print("Delivery fee: ",self.delivery_fee)
        print("Total price: ",self.total_price)

        
   

