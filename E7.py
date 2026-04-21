#Condicionales en Python
#Leslie Pamela Velásquez Tzarax (29)

#Sistema de asignación de proyectos para desarrolladores 
print("-----Asignar proyectos-----") #Decorador
años = int(input("Ingrese sus años de experiencia: ")) #Pedimos los años de experiencia
tecnologia = input("¿Qué tipo de tecnología prefiere trabajar? (backend, frontend, fullstack)   ").capitalize() #Preguntamos el tipo de tecnología

#Evaluamos si es senior o junior
if años >= 5 :
    senior = True
else :
    senior = False #Junior

#-----------------------------------------------------------------------

    #Si es senior
if  tecnologia == "Backend" and senior:
    print("Proyecto asignado: Microservicios para banca digital.")
elif tecnologia == "Frontend" and senior :
    print("Proyecto asignado: Plataforma de ventas en tiempo real.")
elif tecnologia == "Fullstack" and senior : 
    print("Proyecto asignado: Sistema ERP completo")

    #Si es Junior
elif tecnologia == "Backend" and not senior :
    print("Proyecto asignado: APIs básicas para e-commerce.")
elif tecnologia == "Frontend" and not senior : 
    print("Proyecto asignado: Diseño de landing pages.")
elif tecnologia == "Fullstack" and not senior :
    print("Proyecto asignado: Módulo de autenticación para usuarios.")
else :
    #Si se ingresa mal tecnología
    print("ERROR: La tecnología ingresada no fue reconocida.")