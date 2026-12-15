actual_candles = 200
spirit_traveler_price = 183
if actual_candles >= spirit_traveler_price:
    candles_left = actual_candles - spirit_traveler_price
    print(f"you'll have {candles_left} riminder")
else:
    candles_needed = spirit_traveler_price - actual_candles
    print(f"You need: {candles_needed}  to do the purchase")