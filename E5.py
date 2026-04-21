#Condicionales en Python
#Leslie Pamela Velásquez Tzarax (29)

#Menú interactivo de selección de bebidas
print("-----Menú de bebidas-----") #Decorador
print("Opción 1: Café") #Imprimimos menú
print("Opción 2: Té") 
print("Opción 3: Chocolate caliente")

bebida = int(input("Ingrese el número según la bebida que deseas: ")) #Pedimos el número correspondiente a la bebida.

#Evaluamos el número de bebida
if bebida == 1 :
    print("Has escogido café.")
elif bebida == 2:
    print("Has escogido té.")
elif bebida == 3 :
    print("Has escogido chocolate caliente.")
else : 
    print("Opción inválida. Asegúrate de revisar el menú correctamente.")