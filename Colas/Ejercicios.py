'''P1: Fila con tickets numerados
Simulador con tickets automáticos: al llegar un cliente se le asigna un número (1, 2, 3...). Al atender, se llama el siguiente.
Entrada: 3 llegadas, 2 atenciones
Salida esperada: atendidos 1 y 2; quedan: [ticket 3]'''
from collections import deque

cola = deque()
proximo = 1

while True:
    print("\n1.Llega 2.Atender 3.Ver cola 4.Salir")
    op = input("Opción: ")

    if op == "1":
        cola.append(proximo)
        print(f"Ticket {proximo} asignado. {len(cola)} en espera.")
        proximo += 1
    elif op == "2":
        if not cola:
            print("Sin clientes")
        else:
            print(f"Turno {cola.popleft()}")
    elif op == "3":
        print(list(cola))
    elif op == "4":
        break


'''P2: Round-robin (turno rotativo)
Se rotan turnos entre jugadores. Al «terminar el turno», el jugador vuelve al final de la cola. Muestra 10 turnos consecutivos.
Entrada: jugadores = [A, B, C]
Salida esperada: A, B, C, A, B, C, A, B, C, A'''
from collections import deque

jugadores = deque(["Ana", "Beto", "Carlos"])

for turno in range(10):
    actual = jugadores.popleft()      # sale del frente
    print(f"Turno {turno+1}: {actual}")
    jugadores.append(actual)          # vuelve al final


'''P3: Cola con máximo (histórico)
Cola normal, pero con un método adicional maximo_visto() que retorna el máximo valor que HA PASADO por la cola (aunque ya haya salido).
Entrada: encola 5, 3, 8, 2 y desencola todo
Salida esperada: Máximo visto: 8'''
from collections import deque

class ColaConMax:
    def __init__(self):
        self._datos = deque()
        self._max_visto = float("-inf")

    def encolar(self, v):
        self._datos.append(v)
        if v > self._max_visto:
            self._max_visto = v

    def desencolar(self):
        if not self._datos:
            raise IndexError("vacía")
        return self._datos.popleft()

    def maximo_visto(self):
        return self._max_visto


c = ColaConMax()
for x in [5, 3, 8, 2]:
    c.encolar(x)
while c._datos:
    print(c.desencolar())
print("Máximo visto:", c.maximo_visto())


'''P4: Simulador de café: dos cajas
Los clientes llegan a UNA cola. Hay 2 cajas; cada una toma al primero de la cola cuando queda libre. Cada cliente tarda entre 30 y 90 segundos. Simula 10 clientes.
Entrada: 10 clientes
Salida esperada: Tiempo total: ~350s'''
import random
from collections import deque

random.seed(42)                     # para reproducibilidad
cola = deque([f"Cliente-{i+1}" for i in range(10)])

# Dos cajas: cada una guarda (cliente, tiempo_restante) o None si libre
cajas = [None, None]

segundo = 0

while cola or any(cajas):
    # Cada caja libre agarra al primero
    for i in range(2):
        if cajas[i] is None and cola:
            cliente = cola.popleft()
            tiempo = random.randint(30, 90)
            cajas[i] = [cliente, tiempo]
            print(f"[{segundo}s] Caja {i+1}: atendiendo a {cliente} ({tiempo}s)")

    # Cada caja ocupada trabaja 1 segundo
    for i in range(2):
        if cajas[i]:
            cajas[i][1] -= 1
            if cajas[i][1] == 0:
                print(f"[{segundo+1}s] Caja {i+1}: terminó con {cajas[i][0]}")
                cajas[i] = None

    segundo += 1

print(f"\nTiempo total: {segundo}s")
