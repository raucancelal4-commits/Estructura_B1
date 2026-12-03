'''P1: Contar nodos y aristas
Método estadisticas() que retorne cuántos nodos y cuántas aristas hay.
Entrada: grafo de 5 nodos, 6 aristas
Salida esperada: (5, 6)'''
def estadisticas(self):
    nodos = len(self.adyacencia)
    # cada arista se cuenta dos veces (en cada extremo) si no es dirigido
    aristas = sum(len(v) for v in self.adyacencia.values())
    if not self.dirigido:
        aristas //= 2
    return nodos, aristas


'''P2: Grado de un nodo
Método grado(nodo) que retorne cuántas conexiones tiene ese nodo.
Entrada: grado(GYE) en el ejemplo
Salida esperada: 3'''
def grado(self, nodo):
    return len(self.adyacencia.get(nodo, []))


'''P3: Componentes conexos
Un grafo puede tener varios «grupos» aislados entre sí. Retornar cuántos componentes conexos hay.
Entrada: 6 nodos en 2 grupos
Salida esperada: 2 componentes'''
def componentes_conexos(self):
    """Cuenta cuántos «trozos» aislados hay en el grafo."""
    visitados = set()
    componentes = 0

    for nodo in self.adyacencia:
        if nodo not in visitados:
            # nuevo componente; hago BFS/DFS desde aquí
            componentes += 1
            self._bfs_marcar(nodo, visitados)
    return componentes

def _bfs_marcar(self, inicio, visitados):
    from collections import deque
    cola = deque([inicio])
    visitados.add(inicio)
    while cola:
        nodo = cola.popleft()
        for v in self.adyacencia[nodo]:
            if v not in visitados:
                visitados.add(v)
                cola.append(v)


'''P4: Todos los caminos entre A y B
Retornar la lista de todos los caminos posibles entre dos nodos (sin repetir nodos).
Entrada: GYE → MEC
Salida esperada: [GYE, UIO, MEC], [GYE, MTA, UIO, MEC]'''
def todos_caminos(self, origen, destino):
    """Retorna lista de todos los caminos simples de origen a destino."""
    resultado = []
    self._buscar_caminos(origen, destino, [origen], resultado)
    return resultado

def _buscar_caminos(self, actual, destino, camino_hasta_ahora, resultado):
    if actual == destino:
        resultado.append(list(camino_hasta_ahora))   # copia
        return
    for vecino in self.adyacencia.get(actual, []):
        if vecino not in camino_hasta_ahora:         # evitar ciclos
            camino_hasta_ahora.append(vecino)
            self._buscar_caminos(vecino, destino, camino_hasta_ahora, resultado)
            camino_hasta_ahora.pop()                 # backtracking
