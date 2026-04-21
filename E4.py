#Condicionales en Python
#Leslie Pamela Velásquez Tzarax (29)

#Sistema de validación de acceso a parque de diversiones
print("-----Acceso a la Montaña Rusa-----") #Decorador
altura = float(input("Ingrese su altura en metros: ")) #Pedimos la altura

#Evaluamos la altura
if altura >= 1.30 :
    print("Bienvenido, sigue adelante para subirte a la montaña rusa.")
elif altura >= 1.20 and  altura <= 1.29 :
    print("Puedes entrar con un acompañante.")
else :
    print("No puedes subir, eres muy pequeño.")