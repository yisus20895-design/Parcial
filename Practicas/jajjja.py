from Listas import PRODUCTS

a = PRODUCTS
for i in a:
    print("¿Que desea hacer?")
    print("lista actual de productos: "), print( PRODUCTS )
    print("1) Agregar fruta")
    print("2)quitar alguna fruta")
    opcion=  input("selecione un numero: ")
    if opcion == 1:
        print("cual fruta desea agregar")
    opcion_agregar = input("escriba la fruta: ")
    PRODUCTS.append(opcion_agregar)
    if opcion == 2:
        Opcion_eliminar= input