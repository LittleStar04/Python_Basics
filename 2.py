billetera = 150
# Subtracts expenses from a wallet and stops when out of funds
while True:
    billetera -= 40
    print(f"Dinero restante: {billetera}")
    if billetera <= 0:
        print("¡Alerta! Fondos insuficientes")
        break