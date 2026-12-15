energy = 3
gem = 0
while energy > 0:
    choice = str(input("What choices do you have  sr?"))
    if choice == "search":
        gem += 1
        energy -= 1
    elif choice == "leave":
        break
    else:
        print("Invalid choice")
print(f"what you take home is that: {gem} gem and {energy} energy left")
print("Execution Finished!")
