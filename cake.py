
# Create a class

class Cake:
    def __init__(self, name, price, ingredients, stock, description, size):
        self.name = name
        self.price = price
        self.ingredients = ingredients
        self.stock = stock
        self.description = description
        self.size = size

    def details(self):
        print("Cake Details: ")
        print("-------------")
        print("Cake name: ",self.name)
        print("Description: ",self.description)
        print("Price : ",self.price)
        print("Ingredients: ",self.ingredients)
        print("No. of cakes available: ",self.stock)
        print("Size: ",self.size)



# Create an object outside the class

chocolate = Cake(
    "Chocolate Cake",
    25.00,
    ["Chocolate", "Flour", "Sugar"],
    10,
    "Rich chocolate sponge cake",
    "Medium"
)
vanilla = Cake(
    "Vanilla Cake", 22.00,["Vanilla", "Flour", "Sugar"],
    5, "Soft Vanilla eggless Sponge cake", "Large"
)
##still working on this 
black_forest = Cake(
    "Black Forest Cake", 30.00,["Chocolate", "Flour", "Sugar", "Cherries", "Eggs", "Cream"],
    5, "Soft rich chocolate sponge with cherries and whipped cream", "Large"
)
sponge = Cake(
    "Sponge Cake", 20.00,["Flour", "Eggs", "Sugar", "Butter"], 12,
    "Light and fluffy traditional cake", "Medium"
)
cheesecake = Cake(
    "Cheese Cake", 28.00,["Cream Cheese", "Biscuits", "Butter", "Sugar"],
    6,
    "Creamy cheesecake with crunchy biscuit base", "Medium"
)
#storing all cakes object in dict
cakes = {
    1: chocolate,
    2: vanilla,
    3: black_forest,
    4: sponge,
    5: cheesecake
}
# Test cake object

# Test all cake objects

if __name__ == "__main__":
    employee_pin = "3769"
    entered_pin = input("Enter employee PIN:")

    if entered_pin == employee_pin:
        print("Access granted")

        for key, cake in cakes.items():
            print(key,cake.name, cake.stock)

        selected_cake = int(input("Enter your cake number: "))

    if selected_cake in cakes:
        cake = cakes[selected_cake]
        print("Current Stock:", cake.stock)
# New section stars here
    action = input("Would you like to add or remove cakes? ").lower()
    if action == "add":
        additional_stock =int(input("How many cakes would you like to add: "))
        cake.stock = cake.stock + additional_stock

    elif action == "remove":
        removed_stock = int(input("How many cakes would you like to remove? "))
        cake.stock =cake.stock - removed_stock

        cake.stock += int(input("Would you like to add more cakes? Enter quantity or 0: "))
        print("Updated Stock:", cake.stock)

    else:
        print("Invalid cake selection")

else:
    print("Access denied")
    
# #     for key, cake in cakes.items():
#         print(f"\nCake Number: {key}")
#         print(cake.name)
#         print(cake.price)
#         print(cake.ingredients)
#print(cake.stock)
#         print(cake.description)
#         print(cake.size)
# ####
   
        


    