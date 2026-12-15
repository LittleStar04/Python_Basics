# Function with return that calculates total fuel per container
def multiply_fuel(containers, 
liters_per_container):
    total_fuel = containers * liters_per_container
    return total_fuel
result =  multiply_fuel(5, 100)
print("Total fuel: " + str(result))

    