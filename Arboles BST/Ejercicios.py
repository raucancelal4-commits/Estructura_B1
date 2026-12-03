'''P1: Contar nodos del árbol
Método contar() que retorne cuántos nodos hay en total.
Entrada: árbol con 7 nodos
Salida esperada: 7'''
def contar(self):
    return self._contar_rec(self.raiz)

def _contar_rec(self, nodo):
    if nodo is None:
        return 0
    return 1 + self._contar_rec(nodo.izq) + self._contar_rec(nodo.der)


'''P2: Mínimo y máximo
Métodos minimo() y maximo(). En un BST, el mínimo está lo más a la izquierda posible, y el máximo lo más a la derecha.
Entrada: BST con 50, 30, 70, 20, 40, 60, 80
Salida esperada: min=20, max=80'''
def minimo(self):
    if not self.raiz:
        return None
    nodo = self.raiz
    while nodo.izq:
        nodo = nodo.izq
    return nodo.valor

def maximo(self):
    if not self.raiz:
        return None
    nodo = self.raiz
    while nodo.der:
        nodo = nodo.der
    return nodo.valor


'''P3: ¿Es un BST válido?
Método es_bst_valido() que retorne True si el árbol cumple la propiedad BST. Truco: hacer un inorden y verificar que esté ordenado.
Entrada: árbol correcto
Salida esperada: True'''
def es_bst_valido(self):
    valores = self.inorden()
    for i in range(1, len(valores)):
        if valores[i] <= valores[i-1]:
            return False
    return True


'''P4: Altura del árbol
Método altura() que retorne el número máximo de niveles.
Entrada: árbol de la imagen
Salida esperada: 3'''
def altura(self):
    return self._altura_rec(self.raiz)

def _altura_rec(self, nodo):
    if nodo is None:
        return 0
    return 1 + max(self._altura_rec(nodo.izq),
                   self._altura_rec(nodo.der))
