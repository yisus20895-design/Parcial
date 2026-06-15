def edad():
    try:
        age =int(input("Ingrese Edad del Usuario: "))
        if age >= 18:
            print("Eres mayor de Edad")
        else:
                print("Eres menor de Edad")
    except ValueError:
        print("Ingrese un valor numerico")

edad()