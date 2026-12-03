'''P1 — Vehiculo → Auto / Moto
Entrada: auto = Auto('Toyota', 'Corolla', 4)
Proceso: Base Vehiculo(marca, modelo); Auto añade puertas y Moto añade cilindraje.
Salida: Toyota Corolla — 4 puertas'''
class Vehiculo:
    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo

    def __str__(self):
        return f"{self.marca} {self.modelo}"


class Auto(Vehiculo):
    def __init__(self, marca, modelo, puertas):
        super().__init__(marca, modelo)
        self.puertas = puertas

    def __str__(self):
        return f"{self.marca} {self.modelo} — {self.puertas} puertas"


class Moto(Vehiculo):
    def __init__(self, marca, modelo, cilindraje):
        super().__init__(marca, modelo)
        self.cilindraje = cilindraje

    def __str__(self):
        return f"{self.marca} {self.modelo} — {self.cilindraje}cc"


auto = Auto("Toyota", "Corolla", 4)
moto = Moto("Honda", "CBR", 600)
for v in [auto, moto]:
    print(v)


'''P2 — Animal → Perro / Gato / Ave
Entrada: tres animales
Proceso: Base Animal(nombre) con hablar(); cada hija sobrescribe su sonido.
Salida: Rex: Guau, Felix: Miau, Piolín: Pío'''
class Animal:
    def __init__(self, nombre):
        self.nombre = nombre

    def hablar(self):
        print(f"{self.nombre}: (sonido)")


class Perro(Animal):
    def hablar(self):
        print(f"{self.nombre}: ¡Guau!")


class Gato(Animal):
    def hablar(self):
        print(f"{self.nombre}: Miau")


class Ave(Animal):
    def hablar(self):
        print(f"{self.nombre}: Pío pío")


animales = [Perro("Rex"), Gato("Felix"), Ave("Piolín")]
for a in animales:
    a.hablar()


'''P3 — Empleado → PorHoras / Fijo
Entrada: por horas 160 h × $8, fijo $1500
Proceso: Base Empleado con sueldo_mensual() abstracto; cada hija lo calcula a su manera.
Salida: 1280.00, 1500.00'''
class Empleado:
    def __init__(self, nombre):
        self.nombre = nombre

    def sueldo_mensual(self):
        raise NotImplementedError

    def __str__(self):
        return f"{self.nombre}: ${self.sueldo_mensual():.2f}"


class EmpleadoPorHoras(Empleado):
    def __init__(self, nombre, horas, tarifa):
        super().__init__(nombre)
        self.horas = horas
        self.tarifa = tarifa

    def sueldo_mensual(self):
        return self.horas * self.tarifa


class EmpleadoFijo(Empleado):
    def __init__(self, nombre, sueldo):
        super().__init__(nombre)
        self.sueldo = sueldo

    def sueldo_mensual(self):
        return self.sueldo


empleados = [EmpleadoPorHoras("Ana", 160, 8), EmpleadoFijo("Luis", 1500)]
nomina = 0
for e in empleados:
    print(e)
    nomina += e.sueldo_mensual()
print(f"Total nómina: ${nomina:.2f}")
