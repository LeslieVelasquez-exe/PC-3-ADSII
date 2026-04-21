#Condicionales en Python
#Leslie Pamela Velásquez Tzarax (29)

#Validación de elegibilidad para bono de desempeño
print("-----Bono de desempeño-----") #Decorativo
nombre = input("Ingrese su nombre: ") #Pedimos el nombre del empleado
#Pedimos la cantidad de proyectos que completó
proyectos = int(input("Ingrese la cantidad de proyectos que completó en el año: "))
#Pedimos la cantidad de cursos que hizo
cursos = int(input("Ingrese la cantidad de cursos que completó en el año: "))
#preguntamos si se recibió reconocimientos
#True = Sí; False = No 
reconocimiento = bool(input("¿Recibió reconocimientos?"))

#Evaluamos la cantidad de proyectos, cursos y si hay reconocimiento
if proyectos >= 5 and cursos >= 3 and reconocimiento :
    print("Felicidades ", nombre, ".Fuiste elegido para el máximo bono.")
elif proyectos >= 3 and cursos >= 2 :
    print("Eres elegible para un bono estándar, ", nombre, ".")
elif proyectos >= 1 :
    print("Recibirás el bono de participación, ", nombre, ".")
else :
    #Si no
    print("Lo sentimos, pero no calificas para bono este año. Suerte para la próxima, ", nombre, ".")