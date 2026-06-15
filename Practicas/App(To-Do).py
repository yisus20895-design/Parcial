#funciones

def agregarnota():
    return

#Menu, [1] Ver Tareas, [2] Agregar Tareas, [3] Marcar como completada, [4] Salir
Notas = []
val = True
check = 0
while val  == True:
    try:
        print("......Block de tareas......\n")
        print("[1] Ver Tareas\n")
        print("[2] Agregar Tareas\n")
        print("[3] Marcar tarea completada\n")
        print("[4] Salir del programa\n")
        opcion = int(input("Ingrese la opcion a ejecutar: "))

        if opcion == 1:
            print(".....Mis Tareas..... \n")
            for check, nott in enumerate(Notas):
                    print(f"{check}. {nott}")
            print("......................\n")

        elif opcion == 2:
            while opcion == 2:
                opcion2 = input("Desea agregar una tarea nueva (si/no): ")
                if opcion2 == "si":
                    nota = input("Nota nueva: ")
                    Notas.append(nota)
                    print("Se agrego con exito su nota")
                elif opcion2 == "no":
                    break
                else:
                    print("Ingrese bien el valor")
        elif opcion == 3:
            while opcion == 3:
                print()
        else:
            print("Ingrese bien la opcion")    
    except:
        print("Error de valor ingrese un dato correcto")