class Pasajero:
    def __init__(self, nombre, cedula, edad, anios):
        self.nombre = nombre
        self.cedula = cedula
        self.edad = edad
        self.anios = anios

    def __str__(self):
        return f"{self.nombre} ({self.cedula}) - {self.edad} años - {self.anios} años"

    def cumplir_anios(self):
        self.edad += 1


# --- Programa principal ---
p1 = Pasajero("Ana", "0912345678", 28, 10)
p2 = Pasajero("Luis", "0987654321", 35, 35)
p3 = Pasajero("Diana", "0923456789", 22, 45)
p2.cumplir_anios()
print(p1)
print(p2)
print(p3)

range(5)