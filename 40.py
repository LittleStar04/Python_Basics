inventory = ["diamond", "Ruby"]
print(len(inventory))
inventory.append("Coin")
inventory.append("Copper bar")
print(len(inventory))
inventory.remove("Ruby")
print(len(inventory))
while len(inventory) <=5:
    new_treasure = str(input("Do you need to collect new treasure? (si/no)"))
    new_treasure == "si"    
    print("You can collect more treasure!")
    the_treasure = str(input("What do you want to add?"))
    inventory.append(the_treasure)
    print(len(inventory))
print("Inventory is full!")
print(inventory)
if new_treasure == "no":
    print("Alright you can go")
    