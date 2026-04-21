#Condicionales en Python
#Leslie Pamela Velásquez Tzarax (29)

#Clasificación de tickets de soporte técnico
print("-----Soporte técnico-----") #Decorativo

#Preguntamos el área del problema
area = input("¿Cuál es el área del problema? (software, hardware, red)").upper()
#preguntamos la gravedad del problema
gravedad = input("¿Cuál es la gravaedad del problema? (alta, media, baja)").upper()

#Evaluamos el problema

    #Si el problema es de gravedad alta
if area == "SOFTWARE" and gravedad == "ALTA" :
    print("TICKET: Prioridad crítica. | Escalar a desarrolladores senior.")
elif area == "HARDWARE" and gravedad == "ALTA" :
    print("TICKET: Prioridad crítica.  | Enviar equipo de reparación.")
elif area == "RED" and gravedad == "ALTA" :
    print("TICKET: Prioridad crítica. | Escalar a administradores de red.")

    #Si el problema es de gravedad media
elif area == "SOFTWARE" and gravedad == "MEDIA" :
    print("TICKET: Prioridad alta. | Resolver en menos de 24h.")
elif area == "HARDWARE" and gravedad == "MEDIA" :
    print("TICKET: Prioridad alta. | Evaluación remota.")
elif area == "RED" and gravedad == "MEDIA" :
    print("TICKET: Prioridad alta. | Diagnóstico inmediato.")

    #Si el problema es de gravedad baja
else :
    print("TICKET: Prioridad normal.   | Programar revisión en 48h.")