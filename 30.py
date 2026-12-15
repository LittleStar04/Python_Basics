energy = 3
gem = 0
while energy > 0:
    choice = str(input("What choice do you choose?"))
    if choice == "search":
        gem += 1
        energy -= 1
    elif choice == "leave":
        break
    else:
        print("You just have the same , but thanks for visiting us!")
print(f"You have: {energy} energy reminders and {gem} final gem. ")
print("execution finished!")
    