# Simulates energy drain and stops the loop with break at 20
energy = 100
while True :
    energy -= 30
    print(f"Energía actual: {energy}")
    if energy <= 20:
        print("¡Alerta! Fatiga detectada, descanso obligatorio")
        break