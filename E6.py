#Condicionales en Python
#Leslie Pamela Velásquez Tzarax (29)

#Diagnóstico básico de computadora en Soporte Técnico
print("-----Soporte técnico-----") #Decorador

#True = Sí; False = No.
enciende = bool(input("¿La computadora enciende? ")) #Preguntamos si enciende la computadora
pitidos = bool(input("¿Escucha pitidos al encender? ")) #Preguntamos si al encender se escuchan pitidos
imagen = bool(input("¿El monitor muestra imagen?")) #Preguntamos si el monitor muestra imagen

#Evaluamos el problema
if enciende :
    if pitidos :
        print("DIAGNÓSTICO: Fallo de Hardware. ")
    else :
        if imagen :
            print("DIAGNÓSTICO: Fallo de monitor o tarjeta gráfica.")
        else :
            print("DIAGNÓSTICO: La computadora debería funcionar.")
else :
    print("DIAGNÓSTICO: Fallo en la conexión eléctrica.")