# GenerationProject

# 🍰 CAKE & CODE

## User Guide

*How to browse the menu, order a cake and check out*

---

## 1. Welcome

Cake & Code is a simple ordering program for a small cake shop. You can look through the menu, read about each cake, add cakes to your order, check what you have picked so far and then finish with a total.

You control everything by typing a single letter or number and pressing **Enter**. There is nothing to click, so feel free to explore the available options.

## 2. Before you start

You will need Python installed on your computer. The program is made of four parts that need to sit together in the same folder:

| File | Purpose |
|------|---------|
| `cake.py` | Holds the cake details and the five cakes on offer. |
| `menu.py` | Builds and displays the menu. |
| `order.py` | Keeps track of your order, the total and any discount. |
| `main.py` | Runs the ordering screen and welcomes you to the shop. |

## 3. Starting the program

1. Open a terminal or command prompt in the folder that holds the program files.
2. Run the main program file with Python:

   ```bash
   python main.py
   ```

3. The welcome screen appears and waits for you to type something.

```text
---WELCOME TO CAKE & CODE---

Please select an option below

Display Menu [M] | Order Cake [O] | Cake Details [D]
Review Order [R] | Checkout [C]

Enter: _
```

## 4. The main menu

Every time you see the line starting with Display Menu, you are at the main menu. Type one of the letters below and press Enter. Capital and lowercase letters both work.

| Type | Option | What it does |
|------|--------|--------------|
| M | Display Menu | Shows every cake with its number, name, price and a short description. |
| O | Order Cake | Lets you pick a cake by its number and adds it to your order. |
| D | Cake Details | Shows the full details of one cake: price, ingredients, stock, description and size. |
| R | Review Order | Lists everything in your order so far, with the total. |
| C | Checkout | Finishes your visit and leaves the program. |

## 5. Our cakes

There are five cakes on the menu. Use the number in the first column whenever the program asks you which cake you want.

| No. | Cake | Size | Price | Description | Main ingredients |
|-----|------|------|-------|-------------|------------------|
| 1 | Chocolate Cake | Medium | €25.00 | Rich chocolate sponge cake | Chocolate, flour, sugar |
| 2 | Vanilla Cake | Large | €22.00 | Soft vanilla eggless sponge cake | Vanilla, flour, sugar |
| 3 | Black Forest Cake | Large | €30.00 | Soft rich chocolate sponge with cherries and whipped cream | Chocolate, flour, sugar, cherries, eggs, cream |
| 4 | Sponge Cake | Medium | €20.00 | Light and fluffy traditional cake | Flour, eggs, sugar, butter |
| 5 | Cheese Cake | Medium | €28.00 | Creamy cheesecake with crunchy biscuit base | Cream cheese, biscuits, butter, sugar |

> **Allergy note:** The ingredients listed are prototype data and should not be treated as verified allergen information. The Vanilla Cake is described as eggless in the program.

<img src="img/Black_Forest_cake.jpg" width="200" />
<img src="img/Cheesecake.jpg" width="200" />
<img src="img/Choco_cake.jpg" width="200" />
<img src="img/Sponge_cake.jpg" width="200" />
<img src="img/Vanilla_cake.jpg" width="200" />

## 6. Step by step

### 6.1 View the menu

1. At the main menu, type **M** and press Enter.
2. The full menu is printed, one cake after another.
3. You are then taken back to the main menu.

```text
-----Cake Shop Menu-----

1. Cake name: Chocolate Cake
Price: 25.0
Description: Rich chocolate sponge cake

----------------

2. Cake name: Vanilla Cake
...
```

### 6.2 Order a cake

1. Type **O** and press Enter.
2. When asked which cake you would like, type its number from the table in Section 5.
3. The program confirms with a short message such as `Added: Chocolate Cake`.
4. Want another? Choose **O** again. Each time you order, the cake is added to the same order.
5. Changed your mind? Type **q** at the cake number prompt to go back to the main menu without ordering anything.

### 6.3 See the details of a cake

1. Type **D** and press Enter.
2. Enter the number of the cake you are curious about.
3. The program shows its price, ingredients, stock, description and size.
4. Type **q** instead of a number if you would rather go back.

### 6.4 Review your order

1. Type **R** and press Enter.
2. Your cakes are listed with their prices, followed by the total in euro.

```text
--- Your Order ---

Chocolate Cake - €25.0
Sponge Cake - €20.0

Total: €45.0
```

### 6.5 Check out

1. When you are happy with your order, type **C** and press Enter.
2. The program prints Checkout and finishes.

> **Tip:** Use Review Order before you check out, just to be sure everything looks right.

## 7. Totals, discounts and your saved order

### Your total

The total is simply the price of every cake in your order added together.

### Discounts

The shop can apply a percentage discount to an order. When that happens, the program prints a message such as `Discount applied: 10 %`, and the total shown under Review Order is reduced by that percentage.

For example:

| Description | Amount |
|-------------|--------|
| Original total | €50.00 |
| Discount (10%) | €5.00 |
| Final total | €45.00 |

### Saving your order

The order can also be saved as a plain text file called `order.txt` in the same folder as the program.

It lists each cake with its price, followed by the total. If you save a second order, the new file replaces the old one, so keep a copy if you need it.

## 8. Troubleshooting

| What you see | What to do |
|--------------|------------|
| This is not a valid input, please enter again | Enter a cake number from 1 to 5, or q to go back, when prompted for a cake number. |
| Nothing seems to happen after I type a letter | Make sure you pressed Enter. |
| The cake I want is not in my order | Choose R to review. If it is missing, use O to add it again. |
| The program will not start | Check that Python 3 is installed and that all the program files are in the same folder. |
| I need to leave straight away | Type C at the main menu to check out and exit. |

## 9. Quick reference

| Key | Action |
|-----|--------|
| M | Show the menu |
| O, then 1 to 5 | Add that cake to your order |
| D, then 1 to 5 | See the full details of that cake |
| R | Review your order and total |
| C | Check out and exit |
| q | Go back from a cake number prompt |

---

**Enjoy your cake! 🍰**
