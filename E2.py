#Condicionales en Python
#Leslie Pamela Velásquez Tzarax (29)

#Evaluación de resultados de una competencia
print("-----Resultados-----") #Decorador
lugar = int(input("Ingrese su lugar en la competencia :")) #Pedimos el ingreso del puesto

#Evaluamos los lugares
if lugar == 1 :
    print("¡Felicidades! Ganaste la medalla de oro.")
elif lugar == 2 :
    print("Bien hecho. Ganaste la medalla de plata.")
elif lugar == 3 :
    print("Buen esfuerzo. Ganaste la medalla de bronce")
else :
    print("Gracias por participar.")