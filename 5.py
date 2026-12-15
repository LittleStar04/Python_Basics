def calcular_energia(ranura, 
# Combines a return function and a for loop to calculate energy
potencia_por_ranura):
    energia_total = ranura * potencia_por_ranura
    return energia_total
for ranura in range(1, 5):
    resultado = calcular_energia(ranura, 10)
    print("Ranura " + str(ranura) + "energia: " + str(resultado))