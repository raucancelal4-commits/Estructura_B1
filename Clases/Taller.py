'''Ejercicio 1: Clase Pasajero básica
1.- Entender el problema
Entrada: Los datos de tres pasajeros (nombre, cédula, edad).
Proceso: Definir la clase Pasajero (el molde) y luego crear tres instancias.
Salida: Los tres pasajeros formateados.
2.- Bosquejo a mano
MOLDE (clase Pasajero): nombre, cedula, edad
  - __init__ para crearlos
  - __str__ para mostrarlos
p1 = Pasajero("Ana", ..., 28) -> Ana (091...) - 28 años
3.- Descubrir patrón
Los atributos self.nombre, self.cedula y self.edad pertenecen a cada objeto, no a la clase.
__str__ permite que print(p1) muestre algo útil en vez de <__main__.Pasajero object at 0x...>.
4.- Código'''
class Pasajero:
    def __init__(self, nombre, cedula, edad):
        self.nombre = nombre
        self.cedula = cedula
        self.edad = edad

    def cumplir_anios(self):          # Ahora tú: suma 1 a la edad
        self.edad += 1

    def __str__(self):
        return f"{self.nombre} ({self.cedula}) - {self.edad} años"


p1 = Pasajero("Ana", "0912345678", 28)
p2 = Pasajero("Luis", "0987654321", 35)
p3 = Pasajero("Diana", "0923456789", 22)
print(p1)
print(p2)
print(p3)
p1.cumplir_anios()
print("Después de cumplir años:", p1)


'''Ejercicio 2: Clase CuentaBancaria
1.- Entender el problema
Entrada: Movimientos de la cuenta (depósitos y retiros).
Proceso: Métodos que modifican el estado interno; retirar valida que haya saldo suficiente.
Salida: El saldo tras cada operación.
2.- Bosquejo a mano
cuenta = CuentaBancaria("001")
depositar(100) -> saldo 100
retirar(30)    -> saldo 70
retirar(200)   -> error, no hay suficiente
3.- Descubrir patrón
Los métodos son los protagonistas: cada uno cambia el estado del objeto.
La validación vive junto a los datos (encapsulación); _saldo indica "atributo interno".
4.- Código'''
class CuentaBancaria:
    def __init__(self, numero):
        self.numero = numero
        self._saldo = 0
        self.historial = []           # Ahora tú: historial de operaciones

    def depositar(self, monto):
        if monto <= 0:
            print("Monto inválido")
            return
        self._saldo += monto
        self.historial.append(f"+{monto}")
        print(f"Depósito de ${monto}. Saldo: ${self._saldo}")

    def retirar(self, monto):
        if monto <= 0:
            print("Monto inválido")
            return
        if monto > self._saldo:
            print(f"Saldo insuficiente (tiene ${self._saldo})")
            return
        self._saldo -= monto
        self.historial.append(f"-{monto}")
        print(f"Retiro de ${monto}. Saldo: ${self._saldo}")

    def saldo(self):
        return self._saldo

    def ver_historial(self):
        print("Historial:", ", ".join(self.historial))

    def __str__(self):
        return f"Cuenta {self.numero}: ${self._saldo}"


c = CuentaBancaria("001")
c.depositar(100)
c.retirar(30)
c.retirar(200)
print(c)
print(c.saldo())
c.ver_historial()


'''Ejercicio 3: Clase Producto para tienda
1.- Entender el problema
Entrada: Productos (nombre, precio, stock) y sus operaciones.
Proceso: vender reduce el stock solo si hay suficiente; reabastecer lo aumenta;
valor_inventario = precio * stock.
Salida: El estado del producto y el valor del inventario.
2.- Bosquejo a mano
Producto("Leche", 1.20, 10)
vender(3)          -> stock 7
vender(20)         -> error, sin stock suficiente
reabastecer(5)     -> stock 12
valor_inventario() -> 12 * 1.20 = 14.40
3.- Descubrir patrón
Mismo patrón que CuentaBancaria: validar, actualizar el estado y consultar.
vender retorna True/False para saber desde afuera si la venta se hizo.
4.- Código'''
class Producto:
    def __init__(self, nombre, precio, stock):
        self.nombre = nombre
        self.precio = precio
        self.stock = stock

    def vender(self, cantidad):
        if cantidad > self.stock:
            print(f"Sin stock suficiente ({self.stock} disponibles)")
            return False
        self.stock -= cantidad
        print(f"Vendidas {cantidad} de {self.nombre}. Stock: {self.stock}")
        return True

    def reabastecer(self, cantidad):
        self.stock += cantidad
        print(f"Nuevo stock de {self.nombre}: {self.stock}")

    def valor_inventario(self):
        return self.precio * self.stock

    @staticmethod
    def total_inventario(productos):   # Ahora tú: suma el valor de una lista de productos
        return sum(p.valor_inventario() for p in productos)

    def __str__(self):
        return f"{self.nombre} - ${self.precio:.2f} - stock: {self.stock}"


leche = Producto("Leche", 1.20, 10)
pan = Producto("Pan", 0.50, 30)
print(leche)
leche.vender(3)
print(f"Valor: ${leche.valor_inventario():.2f}")
leche.vender(20)
leche.reabastecer(5)
print(f"Valor total del inventario: ${Producto.total_inventario([leche, pan]):.2f}")
