#Condicionales en Python
#Leslie Pamela Velásquez Tzarax (29)

#Evaluador de seguridad de contraseñas
print("-----Seguridad de contraseñas-----") #Decorador
contraseña = input("Ingrese su contraseña: ") #Pedimos la contraseña

#Si algún caracter es número() desde cada caracter en la contraseña
numeros = any(char.isdigit() for char in contraseña) #Verificamos si tiene números
#Si algún caracter es mayúscula() desde cada caracter en la contraseña
mayusculas = any(char.isupper() for char in contraseña) #Verificamos si tiene mayúsculas

#Evaluamos la contraseña
if len(contraseña) >= 12 and numeros and mayusculas :
    print("La contraseña es fuerte.")
elif len(contraseña) >= 8 and numeros or mayusculas :
    print("La contraseña es moderada.")
else :
    print("La contraseña es muy débil.") 

#Imprimimos los resultados.
print("Longitud: ", str(len(contraseña)))
print("¿Tiene números? : ", numeros)
print("¿Tiene mayúsculas? : ", mayusculas)