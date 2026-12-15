has_vip_pass = bool(input("Do you have a vip pass sr?"))
has_ticket = 
has_candles = 
if has_vip_pass and (has_ticket or has_candles):
    print("You can enter!")
else:
    print("You need at least a  ticket!")