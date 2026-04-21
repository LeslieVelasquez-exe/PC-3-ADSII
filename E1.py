#Condicionales en Python
#Leslie Pamela Velásquez Tzarax (29)

#Sistema de clasificación de temperatura
print("-----Termómetro digital-----") #Decorador
temperatura = int(input("Ingrese la temperatura actual en Celsius: ")) #Pedimos el ingreso de temperatura

#Evaluamos la temperatura
if temperatura > 35 :
    print("ALERTA: Temperatura demasiado alta. | Calor extremo.")
elif temperatura <= 35 and temperatura >= 26 :
    print("Hace calor.")
elif temperatura <= 25 and temperatura >= 16 :
    print("Clima agradable.")
elif temperatura <= 15 and temperatura >= 6 :
    print("Hace frío.")
else :
    print("ALERTA: Temperatura demasiado baja. | Frío extremo.")