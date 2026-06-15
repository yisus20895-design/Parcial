#Teniendo en cuenta la informacion de las listas dadas desarrollar un programa con un menu interactivo, que permita desarrollar las siguientes funcionalidades
#1. Productos:Para la lista de productos va a tener 2 opciones, agregar producto y eliminar producto
#2. MOVIES: Debe permitir realizar las siguientes opciones: agregar una pelicula en un index especifico y eliminar una pelicula en un index especifico
#3. NOMBRES: Imprimir los nombres que inicien con vocal

from LISTA import PRODUCTS
from LISTA import MOVIES
from LISTA import MOVIES2

val = True

while val == True:
    try:
        print("------Menu------")
        print("[1] Productos")
        print("[2] MOVIES")
        print("[3] NOMBRES")
        print("[4] Cerrar programa")
        opcion = int(input("Ingrese el numero de la lista que quiera ingresar: "))

        if opcion == 1:
            try:
                print(PRODUCTS,"\n")
                print("[1] Agregar producto")
                print("[2] Eliminar producto")
                print("[3] Salir")
                valor = int(input("Ingrese el numero de la opcion a realizar: "))
                vall = True
                if valor == 1:
                    try:
                        nuevo = input("Ingrese el nombre del producto: ")
                        
                        if nuevo in PRODUCTS:
                            print("Error este producto ya esta en la lista")
                        else:
                            PRODUCTS.append(nuevo)
                            print("Se a agregado con exito")

                    except:
                        print("Error ingrese un valor correspondiente")
                elif valor == 2:
                    eliminar = input("Ingrese el nombre del producto a eliminar: ")

                    if eliminar in PRODUCTS:
                        PRODUCTS.remove(eliminar)
                        print("La eliminacion fue existosa")
                    elif eliminar not in PRODUCTS:
                        print("El producto a eliminar no existe")
                    else:
                        print("Ingrese bien el nombre del producto")
                elif valor == 3:
                    vall = False
                else:
                    print("Ingrese bien la opcion a escoger")

            except:
                print("Error de dato ingrese un dato correspondiente")
        elif opcion== 2:
            try:
                print(MOVIES, "\n")
                print("[1] Agregar una pelicula 'usando un indice'")
                print("[2] Eliminar una pelicula 'usando su indice'")
                print("[3] Salir")
                num = int(input("Ingrese la opcion a ejecutar: "))
                valt = True
                if num == 1:
                    try:
                      peli = input("Ingrese la pelicula nueva: ")
                      indi = int(input("Ingrese el indice donde se quiere agregar la pelicula: "))
                      if peli in MOVIES:
                            print("Error esta pelicula ya esta en la lista")

                      else:
                            MOVIES.insert(indi, peli)
                            print(f"Se agrego '{peli}' a la lista con exito")  
                    except:
                        print("Error dato")
                elif num == 2:
                    # delete = input("Ingrese el nombre de la pelicula a eliminar: ")
                    indi = int(input("Ingrese el indice de la pelicula a eliminar: "))

                    if indi:
                        MOVIES.pop(indi)
                        print("La eliminacion fue existosa")
                    # elif indi not in MOVIES:
                    #     print("El producto a eliminar no existe")
                    else:
                        print("Ingrese bien el indice de la pelicula")
                elif num == 3:
                    valt = False

            except:
                print("Error ingrese un dato valido")
        elif opcion == 3:
            print("\n----Busqueda de nombres por vocales---- \n")
            print("[1] Busqueda")
            print("[2] Salir")
            funcio=int(input("Ingrese funcion: "))
            valm = True

            if funcio == 1:
                vocal = input("Ingrese la vocal [A], [E], [I], [O], [U]:  ")
                
                if vocal == "A":
                    for vocal in range(len(MOVIES2)):
                        if MOVIES2[vocal].startswith("A"):
                            print(MOVIES2[vocal])
                elif vocal == "E":
                    for vocal in range(len(MOVIES2)):
                        if MOVIES2[vocal].startswith("E"):
                            print(MOVIES2[vocal])
                elif vocal == "I":
                    for vocal in range(len(MOVIES2)):
                        if MOVIES2[vocal].startswith("I"):
                            print(MOVIES2[vocal])
                elif vocal == "O":
                    for vocal in range(len(MOVIES2)):
                        if MOVIES2[vocal].startswith("O"):
                            print(MOVIES2[vocal])
                elif vocal == "U":
                    for vocal in range(len(MOVIES2)):
                        if MOVIES2[vocal].startswith("U"):
                            print(MOVIES2[vocal])
                else:
                    print("Error ingrese una vocal")
            elif funcio == 2:
                valm = False
            else:
                print("Error ingrese nuevamente un dato correcto")

    except:
        print("Error al ingresar un dato no correspondiente")