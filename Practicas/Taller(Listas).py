from Listas import PRODUCTS
from Listas import AVARAGES
from Listas import STATES



print("--------LISTA(products)--------\n")
listaVaciaProducto = []



long  = len(PRODUCTS)
indice = PRODUCTS.index("Aceite")
indice2 = PRODUCTS.index("Azucar")
indice3 = PRODUCTS.index("Queso")
listaVaciaProducto.append(long)
listaVaciaProducto.append(indice)
listaVaciaProducto.append(indice2)
listaVaciaProducto.append(indice3)
listaVaciaProducto.append("Arroz ")
listaVaciaProducto.append("Cafe ")
listaVaciaProducto.append("Sardinas")


print(listaVaciaProducto)
print("Longitud: ", long)
print("\n")

print("---------LISTA(avarage)----------\n")
Val = True
listaVaciaPromedio = ["Nota maxima: "]
longAv = len(AVARAGES)
# Av1 = AVARAGES.index()

Contador = {"perdidas":0, "raspadas":0, "buenas":0 }

print("Longitud: ", longAv)
perdidas = 0
raspadas = 0
buena = 0

for i in range(longAv):
     if AVARAGES[i] < 3.0:
         perdidas += 1
     if AVARAGES[i] >= 3.0 and AVARAGES[i] <= 3.9:
         raspadas += 1
     if AVARAGES[i] >= 4.0:
         buena += 1

valorMaximo = AVARAGES[0]
for i in AVARAGES:
    if i > valorMaximo:
        valorMaximo = i

        
print(f"Perdidas:{perdidas}, Rapadas: {raspadas}, Buenas:{buena}")
# maxval = max(AVARAGES)
# print("Nota maxima: ", maxval)
# listaVaciaPromedio.insert(1, maxval)
listaVaciaPromedio.insert(1, valorMaximo)
print(listaVaciaPromedio)

print("\n------LISTA(states)------\n")

longitud = len(STATES)


falso = 0
positivo = 0

for i in range(longitud):
    if STATES == False:
        falso += 1
    if STATES == True:
        positivo += 1

print(f"Falsos: {falso}, Positivos {positivo}")
print(longitud)