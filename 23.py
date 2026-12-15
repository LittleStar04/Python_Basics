#Using elif for the firts time
actual_candles = int(input("how many  candles do you currently have  Sir?"))
spirit_traveler_price = int(input("What is the price of the spirit traveler you are planning to buy?"))
print("Alright Sir, here is the solution to your problem")
if actual_candles > spirit_traveler_price:
    candles_left = actual_candles - spirit_traveler_price
    print(f"Great! You can buy the traveler! You will have {candles_left} candles left ")
elif actual_candles == spirit_traveler_price:
    candles_left = actual_candles - spirit_traveler_price
    print(f"You can purchase the traveler! but will have {candles_left} candles remaining.")
else: #of couse since actual candles is less than the price in the calculation price will come first, i rememberd mi mistake many time ago, like this to avoid -33
    needed_candles = spirit_traveler_price - actual_candles
    print(f"Sorry! You need {needed_candles} more candles to purchase the traveler.")
    
    