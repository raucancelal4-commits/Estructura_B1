'''Ejercicio 1: BST para gestión de vuelos por ID
Crear un BST donde cada nodo representa un vuelo (por su ID numérico). Inserta 7 vuelos, luego busca uno.
1.- Entender el problema
Entrada: IDs de vuelos
Proceso: insertar con la regla del BST
Salida: resultado de búsquedas
Ejemplo de entrada: vuelos con IDs 50, 30, 70, ...
Salida esperada: buscar(40): True
2.- Bosquejo a mano
Insertar 50 → raíz
Insertar 30 → 3050 → der de 50
Insertar 20 → 2030 → der de 30
...

Buscar 40:
  50: 4030 → der
  40: ¡encontrado! ✓
3.- Descubrir patrón
El caso canónico: llevar el ID como clave para hacer búsquedas rápidas. En un sistema de vuelos con 10 000 vuelos, un BST equilibrado los busca en 13 comparaciones.
El inorden te da los IDs de vuelo ordenados, útil para reportes.
4.- Código'''
class NodoArbol:
    def __init__(self, valor):
        self.valor = valor
        self.izq = None
        self.der = None


class ArbolBST:
    def __init__(self):
        self.raiz = None

    def insertar(self, valor):
        self.raiz = self._insertar_rec(self.raiz, valor)

    def _insertar_rec(self, nodo, valor):
        if nodo is None:
            return NodoArbol(valor)
        if valor < nodo.valor:
            nodo.izq = self._insertar_rec(nodo.izq, valor)
        elif valor > nodo.valor:
            nodo.der = self._insertar_rec(nodo.der, valor)
        return nodo

    def buscar(self, valor):
        return self._buscar_rec(self.raiz, valor)

    def _buscar_rec(self, nodo, valor):
        if nodo is None:
            return False
        if valor == nodo.valor:
            return True
        if valor < nodo.valor:
            return self._buscar_rec(nodo.izq, valor)
        return self._buscar_rec(nodo.der, valor)

    def inorden(self):
        r = []
        self._inorden_rec(self.raiz, r)
        return r

    def _inorden_rec(self, nodo, r):
        if nodo:
            self._inorden_rec(nodo.izq, r)
            r.append(nodo.valor)
            self._inorden_rec(nodo.der, r)


# --- Uso ---
vuelos = ArbolBST()
for v in [50, 30, 70, 20, 40, 60, 80]:
    vuelos.insertar(v)

print("Vuelos ordenados:", vuelos.inorden())
# [20, 30, 40, 50, 60, 70, 80]

for buscado in [40, 35, 80]:
    r = vuelos.buscar(buscado)
    print(f"Vuelo {buscado}: {'encontrado ✓' if r else 'no existe'}")


'''Ejercicio 2: Los tres recorridos: seguir a mano
Sobre un árbol dado, mostrar los tres recorridos (inorden, preorden, postorden) y explicar por qué dan resultados distintos.
1.- Entender el problema
Entrada: el árbol del ejemplo
Proceso: recorrer con las tres reglas
Salida: las tres listas de valores
Ejemplo de entrada: árbol con raíz=1, izq=2, der=3
Salida esperada: inorden [2,1,3], preorden [1,2,3], postorden [2,3,1]
2.- Bosquejo a mano
Árbol:
       1
      / \\
     2   3
    / \\
   4   5

Inorden  (izq-nodo-der):   4, 2, 5, 1, 3
Preorden (nodo-izq-der):   1, 2, 4, 5, 3
Postorden (izq-der-nodo):  4, 5, 2, 3, 1
3.- Descubrir patrón
Los recorridos son la misma recursión, cambia solo el ORDEN de las tres operaciones: visitar izq, visitar nodo, visitar der.
El truco para no confundirlos:
• Inorden: nodo va en medio → izq-NODO-der

• Preorden: nodo va antes → NODO-izq-der

• Postorden: nodo va después → izq-der-NODO
4.- Código'''
class NodoArbol:
    def __init__(self, valor):
        self.valor = valor
        self.izq = None
        self.der = None


def inorden(nodo, r):
    """izq → NODO → der"""
    if nodo:
        inorden(nodo.izq, r)
        r.append(nodo.valor)
        inorden(nodo.der, r)

def preorden(nodo, r):
    """NODO → izq → der"""
    if nodo:
        r.append(nodo.valor)
        preorden(nodo.izq, r)
        preorden(nodo.der, r)

def postorden(nodo, r):
    """izq → der → NODO"""
    if nodo:
        postorden(nodo.izq, r)
        postorden(nodo.der, r)
        r.append(nodo.valor)


# Construyo el árbol del ejemplo:
#        1
#       / \
#      2   3
#     / \
#    4   5
raiz = NodoArbol(1)
raiz.izq = NodoArbol(2)
raiz.der = NodoArbol(3)
raiz.izq.izq = NodoArbol(4)
raiz.izq.der = NodoArbol(5)

resultado = []
inorden(raiz, resultado)
print("inorden:", resultado)               # [4, 2, 5, 1, 3]

resultado = []
preorden(raiz, resultado)
print("preorden:", resultado)              # [1, 2, 4, 5, 3]

resultado = []
postorden(raiz, resultado)
print("postorden:", resultado)             # [4, 5, 2, 3, 1]
