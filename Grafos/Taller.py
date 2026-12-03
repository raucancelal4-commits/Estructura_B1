'''Ejercicio 1: Red de vuelos: ¿hay conexión?
Dado un grafo de vuelos, determinar si se puede llegar de una ciudad a otra (aunque sea con escalas).
1.- Entender el problema
Entrada: grafo y dos ciudades
Proceso: BFS o DFS desde la ciudad origen
Salida: True/False si hay ruta
Ejemplo de entrada: GYE → MEC
Salida esperada: True (vía UIO)
2.- Bosquejo a mano
grafo:
 GYE — UIO — MEC
  |     |
 CUE   MTA

¿GYE → MEC?
 BFS desde GYE:
   visitados = {GYE}
   cola = [GYE]

   pop GYE. Vecinos: UIO, CUE, MTA (no visitados)
   → visitados={GYE, UIO, CUE, MTA}, cola=[UIO, CUE, MTA]

   pop UIO. Vecinos: MEC (no visitado, GYE ya).
   → MEC == fin → True ✓
3.- Descubrir patrón
La pregunta «¿hay ruta?» es equivalente a «¿está el destino en el conjunto de nodos alcanzables?». Un BFS (o DFS) desde el origen te da todos los alcanzables.
Se usa un set de visitados para no volver a un nodo ya explorado — sin él, en un grafo con ciclos entrarías en bucle infinito.
4.- Código'''
from collections import deque

class Grafo:
    def __init__(self):
        self.adyacencia = {}

    def agregar_arista(self, a, b):
        self.adyacencia.setdefault(a, []).append(b)
        self.adyacencia.setdefault(b, []).append(a)

    def hay_ruta(self, inicio, fin):
        """BFS: retorna True si desde inicio se llega a fin."""
        if inicio not in self.adyacencia or fin not in self.adyacencia:
            return False

        visitados = set([inicio])
        cola = deque([inicio])

        while cola:
            nodo = cola.popleft()
            if nodo == fin:
                return True
            for vecino in self.adyacencia[nodo]:
                if vecino not in visitados:
                    visitados.add(vecino)
                    cola.append(vecino)
        return False


# --- Uso ---
g = Grafo()
g.agregar_arista("GYE", "UIO")
g.agregar_arista("GYE", "CUE")
g.agregar_arista("GYE", "MTA")
g.agregar_arista("UIO", "MTA")
g.agregar_arista("UIO", "MEC")
# Ciudad aislada
g.agregar_arista("GPS", "GPS")     # solo se conecta consigo misma

print(g.hay_ruta("GYE", "MEC"))    # True (vía UIO)
print(g.hay_ruta("CUE", "MEC"))    # True (vía GYE → UIO)
print(g.hay_ruta("GPS", "UIO"))    # False (aislada)


'''Ejercicio 2: Grafo de una red social
Modelar amigos en una red. Métodos: son_amigos(a, b), amigos_de_amigos(a) (a distancia 2, sin repetir a los directos).
1.- Entender el problema
Entrada: grafo de amistades
Proceso: vecinos directos y vecinos de vecinos
Salida: listas de amistades
Ejemplo de entrada: Ana-Beto, Ana-Carlos, Beto-Diana
Salida esperada: amigos_de_amigos(Ana) = {Diana}
2.- Bosquejo a mano
Ana ─ Beto ─ Diana
  \\
   Carlos ─ Elena

son_amigos(Ana, Beto) → True (arista directa)
son_amigos(Ana, Diana) → False

amigos_de_amigos(Ana):
  amigos de Ana: {Beto, Carlos}
  amigos de Beto: {Ana, Diana}
  amigos de Carlos: {Ana, Elena}

  candidatos: {Diana, Elena}
  quito los que ya son amigos directos de Ana: {Diana, Elena}
  quito la propia Ana: {Diana, Elena}

  → {Diana, Elena}
3.- Descubrir patrón
Un grafo no dirigido es la representación natural de una red social simétrica (amistad). Para dirigidas (seguidores), la arista solo va en un sentido.
«Amigos de amigos» es literalmente el conjunto de nodos a distancia 2, excluyendo los que ya están a distancia 1 (amigos directos) y a la persona misma.
4.- Código'''
class RedSocial:
    def __init__(self):
        self.amigos = {}      # nombre → set de amigos

    def agregar_persona(self, p):
        if p not in self.amigos:
            self.amigos[p] = set()

    def hacer_amigos(self, a, b):
        self.agregar_persona(a)
        self.agregar_persona(b)
        self.amigos[a].add(b)
        self.amigos[b].add(a)

    def son_amigos(self, a, b):
        return b in self.amigos.get(a, set())

    def amigos_de_amigos(self, persona):
        """Personas a distancia 2 (amigos de mis amigos)."""
        if persona not in self.amigos:
            return set()

        directos = self.amigos[persona]
        candidatos = set()
        for amigo in directos:
            candidatos |= self.amigos[amigo]     # unión

        # Quitar los directos y a la propia persona
        return candidatos - directos - {persona}


# --- Uso ---
red = RedSocial()
red.hacer_amigos("Ana", "Beto")
red.hacer_amigos("Ana", "Carlos")
red.hacer_amigos("Beto", "Diana")
red.hacer_amigos("Carlos", "Elena")

print(red.son_amigos("Ana", "Beto"))            # True
print(red.son_amigos("Ana", "Diana"))           # False
print(red.amigos_de_amigos("Ana"))              # {'Diana', 'Elena'}
print(red.amigos_de_amigos("Beto"))             # {'Carlos'}
