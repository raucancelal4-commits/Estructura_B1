'''Ejercicio 1: Fila de atención en un banco
Simular una fila de banco: los clientes llegan (encolar) y el cajero los atiende en orden (desencolar).
1.- Entender el problema
Entrada: opción del menú y datos
Proceso: menú con encolar/desencolar/frente
Salida: estado de la fila y siguiente en atención
Ejemplo de entrada: llegan 3, atender 1
Salida esperada: atendido: Ana. Quedan: Beto, Carlos
2.- Bosquejo a mano
cola = []

Ana llega  → encolar("Ana")  → [Ana]
Beto llega → encolar("Beto") → [Ana, Beto]
Carlos llega → encolar("Carlos") → [Ana, Beto, Carlos]

atender → desencolar() → "Ana"  → [Beto, Carlos]
frente → "Beto"
3.- Descubrir patrón
Ejercicio directo: FIFO puro. El orden de llegada es el orden de atención.
Usamos deque por eficiencia — aunque para 5 clientes daría igual, es buena costumbre.
4.- Código'''
from collections import deque

cola = deque()

while True:
    print("\n1.Llega cliente 2.Atender 3.Ver frente 4.Ver toda la cola 5.Salir")
    op = input("Opción: ")

    if op == "1":
        nom = input("Nombre: ")
        cola.append(nom)
        print(f"{nom} entró a la fila. {len(cola)} clientes en espera.")

    elif op == "2":
        if not cola:
            print("No hay clientes")
        else:
            atendido = cola.popleft()
            print(f"Atendiendo a: {atendido}. Quedan {len(cola)}.")

    elif op == "3":
        if not cola:
            print("Fila vacía")
        else:
            print(f"Siguiente: {cola[0]}")

    elif op == "4":
        if not cola:
            print("(vacía)")
        else:
            for i, c in enumerate(cola):
                marca = " ← siguiente" if i == 0 else ""
                print(f"  {i+1}. {c}{marca}")

    elif op == "5":
        break


'''Ejercicio 2: Simulador de impresora
Un sistema recibe documentos para imprimir. Los procesa en orden de llegada. Cada documento tarda su número de páginas × 2 segundos.
1.- Entender el problema
Entrada: trabajos con nombre y páginas
Proceso: cola de trabajos, procesar en orden
Salida: estado y tiempos
Ejemplo de entrada: 3 docs: A(5p), B(2p), C(10p)
Salida esperada: Total: 34 segundos
2.- Bosquejo a mano
cola = [(A, 5), (B, 2), (C, 10)]

procesa A → 10s   cola: [(B, 2), (C, 10)], transcurrido=10
procesa B →  4s   cola: [(C, 10)],        transcurrido=14
procesa C → 20s   cola: [],               transcurrido=34

total: 34 segundos
3.- Descubrir patrón
La cola nos garantiza que se atiende en orden de llegada. Cada trabajo se procesa a la vez.
Guardamos tuplas (nombre, páginas). Es un buen patrón cuando el elemento tiene poca estructura y no vale la pena crear una clase.
4.- Código'''
from collections import deque

def procesar_impresora(trabajos):
    cola = deque(trabajos)
    tiempo_total = 0

    while cola:
        nombre, paginas = cola.popleft()      # FIFO: el primero en llegar
        tiempo = paginas * 2
        tiempo_total += tiempo
        print(f"Imprimiendo {nombre}: {paginas} páginas → {tiempo}s "
              f"(acumulado {tiempo_total}s)")

    return tiempo_total


# --- Uso ---
trabajos = [
    ("Contrato.pdf", 5),
    ("Recibo.pdf", 2),
    ("Manual.pdf", 10),
]

total = procesar_impresora(trabajos)
print(f"\nTiempo total: {total}s")


'''Ejercicio 3: Cola de prioridad simple
Extender la cola para que acepte una prioridad. Los de mayor prioridad se atienden primero, y entre iguales, por orden de llegada.
1.- Entender el problema
Entrada: elementos con nombre y prioridad
Proceso: usar múltiples deques (una por nivel de prioridad)
Salida: el orden correcto de atención
Ejemplo de entrada: Ana(1), Luis(3), Diana(1)
Salida esperada: Orden: Luis (3), Ana (1), Diana (1)
2.- Bosquejo a mano
prioridades:
   3 (alta)  → deque([Luis])
   2         → deque([])
   1 (baja)  → deque([Ana, Diana])

atender:
   busca en prioridad 3 → Luis
   busca en prioridad 3 → vacía
   busca en prioridad 2 → vacía
   busca en prioridad 1 → Ana
   busca en prioridad 1 → Diana

resultado: Luis, Ana, Diana ✓
3.- Descubrir patrón
Una cola de prioridad se implementa a menudo con un heap (módulo heapq), pero para pocos niveles de prioridad, una lista de deques (uno por prioridad) es más simple y eficaz.
Python trae heapq para colas de prioridad en producción. Aquí lo hacemos manual para entender.
4.- Código'''
from collections import deque

class ColaPrioridad:
    def __init__(self, niveles=3):
        # Un deque por cada nivel (índice = prioridad, más alto = más urgente)
        self.niveles = niveles
        self.colas = [deque() for _ in range(niveles + 1)]

    def encolar(self, valor, prioridad):
        if not 0 < prioridad <= self.niveles:
            raise ValueError(f"Prioridad entre 1 y {self.niveles}")
        self.colas[prioridad].append(valor)

    def desencolar(self):
        """Saca el de mayor prioridad; entre iguales, el más antiguo."""
        # Recorremos de la prioridad más alta a la más baja
        for i in range(self.niveles, 0, -1):
            if self.colas[i]:
                return self.colas[i].popleft()
        raise IndexError("Cola vacía")

    def __str__(self):
        s = []
        for i in range(self.niveles, 0, -1):
            if self.colas[i]:
                s.append(f"  P{i}: {list(self.colas[i])}")
        return "\n".join(s) if s else "(vacía)"


# --- Uso ---
cp = ColaPrioridad(3)
cp.encolar("Ana", 1)
cp.encolar("Luis", 3)
cp.encolar("Diana", 1)
cp.encolar("Beto", 2)

print(cp)
# P3: ['Luis']
# P2: ['Beto']
# P1: ['Ana', 'Diana']

# Atender en orden
while True:
    try:
        print("Atendiendo:", cp.desencolar())
    except IndexError:
        break
# Luis / Beto / Ana / Diana
