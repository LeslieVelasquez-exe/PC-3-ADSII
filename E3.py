#Condicionales en Python
#Leslie Pamela Velásquez Tzarax (29)

#Calculadora de descuentos en supermercado
print("-----Calculadora-----") #Decorador
monto = float(input("Ingrese el total de su compra en quetzales: ")) #Pedimos el ingreso del monto total de la compra

#Evaluamos el monto
if monto > 500 :
    descuento = monto * 0.2 #Se realiza el cálculo con 20%
elif monto <= 500 and monto >= 300 :
    descuento = monto * 0.15 #Se realiza el cálculo con 15%
elif monto <=299 and monto >= 100:
    descuento = monto * 0.1 #Se realiza el cálculo con 10%
else :
    print("No hay descuento.")
    descuento = 0.00

#Imprimimos el resultado
print("Su descuento por compra es: " + str(descuento))