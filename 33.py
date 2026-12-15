Presupuesto_Mensual = int(input("¿cuáles tu dinero total my dear?"))
Gastos_fijos = int(input("cuáles son sus gastos fijos?"))
Saldo_Restante = Presupuesto_Mensual - Gastos_fijos
print(Saldo_Restante)
if Saldo_Restante >= 100:
    print("¡Puedes comprar tus huevos!")
else:
    print("Mejor sigue ahorrando, la diciplina paga")