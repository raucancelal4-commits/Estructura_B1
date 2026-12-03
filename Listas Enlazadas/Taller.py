'''Ejercicio 1: Insertar en una posición específica
Añadir método insertar_en(pos, data) a ListaEnlazada. Insertar el nuevo nodo en la posición dada (0=inicio, len=final).
1.- Entender el problema
Entrada: posición y dato
Proceso: recorrer hasta la posición anterior, hacer el enlace
Salida: la lista con el nuevo nodo
Ejemplo de entrada: insertar 'X' en pos=2 en [A,B,C,D]
Salida esperada: [A, B, X, C, D]
2.- Bosquejo a mano
insertar_en(2, "X") sobre [A → B → C → D]

pos=0 → sería inicio (usar insertar_inicio)

Recorro hasta el nodo de la posición pos-1 (aquí, B):
   actual = head          (A)
   1 salto: actual = B    ← me detengo aquí

Nuevo nodo:
   nuevo.next = actual.next    (nuevo → C)
   actual.next = nuevo         (B → nuevo)

Resultado: A → B → X → C → D
3.- Descubrir patrón
El truco: para insertar en la posición pos, hay que detenerse en el nodo pos-1 y engancharlo al nuevo. El orden de las dos líneas del enlace importa.
Los casos borde: pos=0 (usa insertar_inicio), pos=len (usa insertar_final), pos inválida (avisa error).
4.- Código'''
class Nodo:
    def __init__(self, data):
        self.data = data
        self.next = None


class ListaEnlazada:
    def __init__(self):
        self.head = None
        self.tamano = 0

    def insertar_inicio(self, data):
        nuevo = Nodo(data)
        nuevo.next = self.head
        self.head = nuevo
        self.tamano += 1

    def insertar_final(self, data):
        nuevo = Nodo(data)
        if not self.head:
            self.head = nuevo
        else:
            actual = self.head
            while actual.next:
                actual = actual.next
            actual.next = nuevo
        self.tamano += 1

    def insertar_en(self, pos, data):
        """Inserta en la posición dada."""
        if pos < 0 or pos > self.tamano:
            raise IndexError(f"Posición {pos} fuera de rango")

        if pos == 0:
            self.insertar_inicio(data)
            return
        if pos == self.tamano:
            self.insertar_final(data)
            return

        # Avanzar hasta el nodo pos-1
        actual = self.head
        for _ in range(pos - 1):
            actual = actual.next

        # Enlazar: primero el nuevo apunta al siguiente, luego actual apunta al nuevo
        nuevo = Nodo(data)
        nuevo.next = actual.next
        actual.next = nuevo
        self.tamano += 1

    def a_lista(self):
        r = []
        actual = self.head
        while actual:
            r.append(actual.data)
            actual = actual.next
        return r


# --- Uso ---
l = ListaEnlazada()
for x in "ABCD":
    l.insertar_final(x)
print(l.a_lista())                              # ['A', 'B', 'C', 'D']

l.insertar_en(2, "X")
print(l.a_lista())                              # ['A', 'B', 'X', 'C', 'D']

l.insertar_en(0, "@")
print(l.a_lista())                              # ['@', 'A', 'B', 'X', 'C', 'D']

l.insertar_en(6, "$")                           # al final
print(l.a_lista())                              # ['@', 'A', 'B', 'X', 'C', 'D', '$']


'''Ejercicio 2: Invertir una lista enlazada
Invertir el orden de los nodos de una lista enlazada, modificando los punteros. NO crear una nueva lista.
1.- Entender el problema
Entrada: una lista enlazada
Proceso: recorrer una vez cambiando los punteros
Salida: la misma lista con los nodos invertidos
Ejemplo de entrada: A → B → C → D
Salida esperada: D → C → B → A
2.- Bosquejo a mano
A → B → C → D → None

Necesito 3 variables: anterior, actual, siguiente

anterior=None, actual=A
  1) siguiente = actual.next    (B)
  2) actual.next = anterior     (A → None)
  3) anterior = actual          (anterior = A)
  4) actual = siguiente         (actual = B)

Repito para B → apunta a A
Repito para C → apunta a B
Repito para D → apunta a C

Al final: head = anterior = D
3.- Descubrir patrón
Este es un clásico de entrevistas. La técnica: tres punteros que van pisándose.
La idea: en cada paso, tomo el nodo actual, guardo dónde iba después, cambio su next para que apunte al anterior, y avanzo.
4.- Código'''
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

    def invertir(self):
        """Invierte la lista in-place — O(n) tiempo, O(1) espacio."""
        anterior = None
        actual = self.head

        while actual:
            siguiente = actual.next   # 1. guardo lo que viene
            actual.next = anterior    # 2. giro el puntero hacia atrás
            anterior = actual         # 3. avanzo anterior
            actual = siguiente        # 4. avanzo actual

        self.head = anterior          # el último visto es la nueva head

    def listar(self):
        a = self.head
        while a:
            print(a.data, end=" → ")
            a = a.next
        print("None")


# --- Uso ---
l = ListaEnlazada()
for x in ["A", "B", "C", "D"]:
    l.insertar_final(x)
l.listar()                                      # A → B → C → D → None
l.invertir()
l.listar()                                      # D → C → B → A → None
