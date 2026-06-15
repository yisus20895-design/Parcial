class Mesa:
    def __init__(self, numero, capacidad):
        self.numero = numero          
        self.capacidad = capacidad    
        self.reservada = False        

    def reservar(self):
        self.reservada = True
        print(f"La mesa {self.numero} ha sido reservada para {self.capacidad} personas.")


print("Reservación")

numeroDeMesa = int(input("Ingrese el número de la mesa a reservar: "))
capacidadDePersonas = int(input("Ingrese la cantidad de personas para esa mesa: "))

mesa_usuario = Mesa(numeroDeMesa, capacidadDePersonas)

mesa_usuario.reservar()