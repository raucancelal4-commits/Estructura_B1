# Clase base que usan los 4 ejercicios (la misma del Taller)
class Nodo:
    def __init__(self, data):
        self.data = data
        self.next = None


class ListaEnlazada:
    def __init__(self):
        self.head = None

    def insertar_final(self, data):
        nuevo = Nodo(data)
        if not self.head:
            self.head = nuevo
        else:
            a = self.head
            while a.next:
                a = a.next
            a.next = nuevo


def crear(datos):
    l = ListaEnlazada()
    for x in datos:
        l.insertar_final(x)
    return l


'''P1: Contar nodos (iterativo)
Método contar() que retorne cuántos nodos hay, recorriéndolos uno a uno (sin usar self.tamano).
Entrada: A → B → C → D
Salida esperada: 4'''
def contar(self):
    n = 0
    actual = self.head
    while actual:
        n += 1
        actual = actual.next
    return n

ListaEnlazada.contar = contar          # se agrega el método a la clase
print(crear(["A", "B", "C", "D"]).contar())          # 4


'''P2: Buscar y retornar posición
Modifica buscar para que retorne la posición (0..n-1) o -1 si no está.
Entrada: buscar 'C' en A→B→C
Salida esperada: 2'''
def buscar_pos(self, data):
    pos = 0
    actual = self.head
    while actual:
        if actual.data == data:
            return pos
        actual = actual.next
        pos += 1
    return -1

ListaEnlazada.buscar_pos = buscar_pos
print(crear(["A", "B", "C"]).buscar_pos("C"))         # 2
print(crear(["A", "B", "C"]).buscar_pos("Z"))         # -1


'''P3: Obtener el n-ésimo desde el final
Método desde_final(k) que retorne el dato del nodo k-ésimo desde el final (k=1 es el último).
Entrada: A→B→C→D→E, k=2
Salida esperada: D'''
def desde_final(self, k):
    # Técnica: dos punteros. Adelanto uno k pasos y luego avanzo los dos juntos.
    if k <= 0:
        return None
    adelantado = self.head
    for _ in range(k):
        if adelantado is None:
            return None       # k mayor que la longitud
        adelantado = adelantado.next
    detras = self.head
    while adelantado:
        adelantado = adelantado.next
        detras = detras.next
    return detras.data

ListaEnlazada.desde_final = desde_final
print(crear(["A", "B", "C", "D", "E"]).desde_final(2))  # D


'''P4: Detectar ciclo
Método tiene_ciclo() que retorne True si algún nodo apunta a uno anterior (formando ciclo). Usa el algoritmo de Floyd (liebre y tortuga).
Entrada: lista sin ciclo
Salida esperada: False'''
def tiene_ciclo(self):
    """Floyd: tortuga avanza 1, liebre 2. Si se encuentran, hay ciclo."""
    tortuga = self.head
    liebre = self.head
    while liebre and liebre.next:
        tortuga = tortuga.next
        liebre = liebre.next.next
        if tortuga is liebre:
            return True
    return False

ListaEnlazada.tiene_ciclo = tiene_ciclo

lista = crear(["A", "B", "C", "D"])
print(lista.tiene_ciclo())        # False

# Hacer que D apunte a B (crear ciclo)
d = lista.head.next.next.next     # A → B → C → D
d.next = lista.head.next          # D → B (ciclo)
print(lista.tiene_ciclo())        # True
