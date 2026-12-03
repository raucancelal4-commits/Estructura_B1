'''Ejercicio 1: Jerarquía Persona → Pasajero / Empleado
1.- Entender el problema
Entrada: Los datos de una persona (nombre, cédula) más los datos propios de cada tipo.
Proceso: Una clase base con lo común y clases hijas con lo específico.
Salida: Una presentación adaptada a cada tipo.
2.- Bosquejo a mano
Persona(nombre, cedula)
   ├── Pasajero(nombre, cedula, codigo_reserva) -> sumar_millas()
   └── Empleado(nombre, cedula, codigo_emp, salario) -> aumentar_salario()
3.- Descubrir patrón
Las hijas llaman a super().__init__() para no repetir lo del padre.
__str__ se sobrescribe en cada hija: mismo nombre, comportamiento distinto (polimorfismo).
4.- Código'''
class Persona:
    def __init__(self, nombre, cedula):
        self.nombre = nombre
        self.cedula = cedula

    def presentarse(self):
        print(f"Soy {self.nombre}, cédula {self.cedula}")

    def __str__(self):
        return f"{self.nombre} ({self.cedula})"


class Pasajero(Persona):
    def __init__(self, nombre, cedula, codigo_reserva):
        super().__init__(nombre, cedula)
        self.codigo_reserva = codigo_reserva
        self.millas = 0

    def sumar_millas(self, m):
        self.millas += m

    def __str__(self):
        return f"Pasajero {self.nombre} [reserva: {self.codigo_reserva}] · {self.millas} millas"


class Empleado(Persona):
    def __init__(self, nombre, cedula, codigo_emp, salario):
        super().__init__(nombre, cedula)
        self.codigo_emp = codigo_emp
        self.salario = salario

    def aumentar_salario(self, porcentaje):
        self.salario *= (1 + porcentaje / 100)

    def __str__(self):
        return f"Empleado {self.nombre} [{self.codigo_emp}] · ${self.salario:.2f}"


class Tripulante(Empleado):            # Ahora tú: hereda de Empleado
    def __init__(self, nombre, cedula, codigo_emp, salario, rol):
        super().__init__(nombre, cedula, codigo_emp, salario)
        self.rol = rol                 # piloto, copiloto, azafata
        self.horas = 0

    def horas_vuelo(self, horas):
        self.horas += horas
        return self.horas

    def __str__(self):
        return f"Tripulante {self.nombre} ({self.rol}) [{self.codigo_emp}] · {self.horas} h de vuelo"


p = Pasajero("Ana", "0912345678", "AB-1234")
e = Empleado("Luis", "0987654321", "EMP-01", 1200)
t = Tripulante("Carla", "0934567890", "EMP-02", 2500, "piloto")
p.sumar_millas(500)
e.aumentar_salario(10)
t.horas_vuelo(8)
p.presentarse()
e.presentarse()
print(p)
print(e)
print(t)


'''Ejercicio 2: Polimorfismo con figuras geométricas
1.- Entender el problema
Entrada: Figuras de distinta forma.
Proceso: Una lista mixta de figuras; cada una calcula su propia área.
Salida: Las áreas de todas con un mismo bucle.
2.- Bosquejo a mano
figuras = [Rectangulo(5,3), Circulo(5), Triangulo(4,3)]
for f in figuras: print(f.area())  -> 15, 78.54, 6
3.- Descubrir patrón
Un solo bucle recorre objetos de tipos distintos y a cada uno le pide area().
La clase base obliga a implementar area() con raise NotImplementedError.
4.- Código'''
import math


class Figura:
    def area(self):
        raise NotImplementedError("Cada figura debe implementar area()")

    def perimetro(self):
        raise NotImplementedError("Cada figura debe implementar perimetro()")


class Rectangulo(Figura):
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def area(self):
        return self.base * self.altura

    def perimetro(self):
        return 2 * (self.base + self.altura)


class Cuadrado(Rectangulo):            # Ahora tú: Cuadrado hereda de Rectangulo
    def __init__(self, lado):
        super().__init__(lado, lado)


class Circulo(Figura):
    def __init__(self, radio):
        self.radio = radio

    def area(self):
        return math.pi * self.radio ** 2

    def perimetro(self):
        return 2 * math.pi * self.radio


class Triangulo(Figura):
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def area(self):
        return (self.base * self.altura) / 2

    def perimetro(self):
        # Triángulo rectángulo: la hipotenusa sale de Pitágoras
        hipotenusa = math.sqrt(self.base ** 2 + self.altura ** 2)
        return self.base + self.altura + hipotenusa


figuras = [Rectangulo(5, 3), Circulo(5), Triangulo(4, 3), Cuadrado(4)]
for f in figuras:
    print(f"{type(f).__name__}: área={f.area():.2f}, perímetro={f.perimetro():.2f}")
total = sum(f.area() for f in figuras)
print(f"Área total: {total:.2f}")
