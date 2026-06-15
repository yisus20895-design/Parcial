#Listas app 
print("\n welcome to zoo")

Animales = []
RegisterAnimals = {}
val = True

while val == True:
    try:
        print("\n")
        print("[1] Registrar Animales \n")
        print("[2] Ver registros de animales \n")
        print("[3] Cerrar \n")
        
        opcion = int(input("Ingrese la opción al elegir: "))
        if opcion == 1:
            while opcion == 1:
                try: 
                    an = input("Ingrese el nombre del animal: ").strip()
                    
                    Animales.append(an)
                    RegisterAnimals[an] = RegisterAnimals.get(an, 0) + 1
                    print(f"Su animal {an} ha sido registrado con exito")

                    salir = input("Desea salir del registro (si/no): ")
                    if salir == "si":
                        break
                    elif salir == "no":
                        continue
                    else:
                        print("ESCRIBA PENDEJO DE MIERDA PARA TIENES ESTUDIOS")

                except:
                      print("Tu mamá")
                    
        elif opcion == 2:
            while opcion == 2:
                try:
                    question = input("Desea veer el registro de los animales añadidos (si/no): ")
                    
                    if question == "si":
                        print(RegisterAnimals)
                    elif question == "no":
                        break
                    else:
                        print("Ostia")

                except:
                    print("No sé")
        elif opcion == 3:
            break

    except:
        print()
