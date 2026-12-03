'''Ejercicio 1: CRUD de pasajeros con clase Pasajero + list
Sistema completo: agregar, listar, buscar por cédula, modificar y eliminar pasajeros. Usa clase Pasajero y una list como contenedor.
1.- Entender el problema
Entrada: opción del menú y datos
Proceso: operaciones sobre la lista con validaciones
Salida: resultado de cada acción
Ejemplo de entrada: 1) Agregar Ana / 3) Buscar por cédula
Salida esperada: Agregado ✓ / Ana (0912...)
2.- Bosquejo a mano
class Pasajero(nombre, cedula)

lista = []
menú:
  1. Agregar    → lista.append(Pasajero(...))
  2. Listar     → for p in lista: print(p)
  3. Buscar     → next((p for p in lista if p.cedula==ced), None)
  4. Modificar  → buscar + p.nombre = nuevo
  5. Eliminar   → lista[:] = [p for p in lista if p.cedula != ced]
  6. Salir      → break
3.- Descubrir patrón
El truco elegante para buscar es next((p for p in lista if p.cedula == ced), None): recorre la lista hasta encontrar el primero que cumple, o retorna None si no existe.
Para eliminar hay dos formas: (a) lista.remove(p) con el objeto encontrado, o (b) reconstruir la lista sin él con list comprehension. La segunda es más «pythonica».
4.- Código'''
class Pasajero:
    def __init__(self, nombre, cedula):
        self.nombre = nombre
        self.cedula = cedula

    def __str__(self):
        return f"{self.nombre} ({self.cedula})"


def buscar_por_cedula(lista, ced):
    """Retorna el objeto o None."""
    return next((p for p in lista if p.cedula == ced), None)


# --- Programa principal ---
lista = []

while True:
    print("\n--- MENÚ ---")
    print("1.Agregar 2.Listar 3.Buscar 4.Modificar 5.Eliminar 6.Salir")
    op = input("Opción: ")

    if op == "1":
        nom = input("Nombre: ")
        ced = input("Cédula: ")
        if buscar_por_cedula(lista, ced):
            print("Ya existe un pasajero con esa cédula")
        else:
            lista.append(Pasajero(nom, ced))
            print("Agregado ✓")

    elif op == "2":
        if not lista:
            print("No hay pasajeros")
        for i, p in enumerate(lista):
            print(f"[{i}] {p}")

    elif op == "3":
        ced = input("Cédula: ")
        p = buscar_por_cedula(lista, ced)
        print(p if p else "No existe")

    elif op == "4":
        ced = input("Cédula: ")
        p = buscar_por_cedula(lista, ced)
        if p:
            p.nombre = input("Nuevo nombre: ")
            print("Modificado ✓")
        else:
            print("No existe")

    elif op == "5":
        ced = input("Cédula: ")
        p = buscar_por_cedula(lista, ced)
        if p:
            lista.remove(p)
            print("Eliminado ✓")
        else:
            print("No existe")

    elif op == "6":
        break


'''Ejercicio 2: Estadísticas de una lista de notas
Dada una lista de N notas, calcular: promedio, máxima, mínima, cantidad de aprobados y el nombre del mejor estudiante (paralelo con nombres).
1.- Entender el problema
Entrada: N, lista de nombres y lista de notas
Proceso: recorridos en paralelo para calcular estadísticas
Salida: todas las métricas
Ejemplo de entrada: 3 estudiantes: Ana=8, Luis=6, Diana=10
Salida esperada: Prom: 8.0, Máx: 10 (Diana), Mín: 6, Aprob: 2/3
2.- Bosquejo a mano
nombres = ["Ana", "Luis", "Diana"]
notas   = [ 8,     6,      10 ]

promedio = (8+6+10) / 3 = 8.0
máxima   = 10 (índice 2 → Diana)
aprobados = 2 (8>=7, 10>=7)
3.- Descubrir patrón
Este ejercicio junta 4 patrones en uno: acumulador (suma), campeón (máximo), contador (aprobados) y búsqueda (nombre del máximo).
Fíjate en el uso de listas paralelas: nombres[i] y notas[i] se refieren a la misma persona. En el módulo siguiente verás cómo un dict o una clase mejora esto.
4.- Código'''
nombres = ["Ana", "Luis", "Diana", "Beto", "Elena"]
notas   = [ 8,     6,      10,      7,      5]

# Python trae todo esto:
print(f"Promedio: {sum(notas) / len(notas):.2f}")
print(f"Máxima: {max(notas)}")
print(f"Mínima: {min(notas)}")

# Aprobados: filtro + len
aprobados = [n for n in notas if n >= 7]
print(f"Aprobados: {len(aprobados)} de {len(notas)}")

# Mejor estudiante: índice del máximo
idx_max = notas.index(max(notas))
print(f"Mejor: {nombres[idx_max]} con {notas[idx_max]}")

# --- Versión manual (para entender qué hace por dentro) ---
suma = 0
maxima = notas[0]
minima = notas[0]
idx_max_manual = 0
aprob_manual = 0

for i in range(len(notas)):
    suma += notas[i]
    if notas[i] > maxima:
        maxima = notas[i]
        idx_max_manual = i
    if notas[i] < minima:
        minima = notas[i]
    if notas[i] >= 7:
        aprob_manual += 1

print(f"\nManual → prom: {suma/len(notas):.2f}, máx: {maxima}, aprob: {aprob_manual}")


'''Ejercicio 3: Ordenar una lista (bubble sort)
Implementar el algoritmo de ordenamiento burbuja sobre una lista. Luego comparar con list.sort().
1.- Entender el problema
Entrada: una lista de números desordenada
Proceso: recorrer varias veces intercambiando pares consecutivos
Salida: la lista ordenada
Ejemplo de entrada: [5, 2, 8, 1, 9]
Salida esperada: [1, 2, 5, 8, 9]
2.- Bosquejo a mano
[5, 2, 8, 1, 9]

Vuelta 1:
  5>2 → swap → [2, 5, 8, 1, 9]
  51 → swap → [2, 5, 1, 8, 9]
  81 → swap → [2, 1, 5, 8, 9]
  51 → swap → [1, 2, 5, 8, 9]

Estable ✓
3.- Descubrir patrón
El bubble sort funciona comparando parejas consecutivas y las intercambia si están desordenadas. Después de cada vuelta, el más grande queda al final (por eso «burbuja»).
Es lento (O(n²)) — solo se enseña por su claridad conceptual. En la vida real siempre usa lista.sort().
4.- Código'''
def bubble_sort(lista):
    n = len(lista)
    # Copia para no modificar el original
    arr = lista[:]
    for vuelta in range(n - 1):
        # Bandera para optimizar: si en una vuelta no hubo swaps, ya está ordenado
        hubo_swap = False
        for i in range(n - 1 - vuelta):
            if arr[i] > arr[i + 1]:
                # Intercambio en una línea
                arr[i], arr[i + 1] = arr[i + 1], arr[i]
                hubo_swap = True
        if not hubo_swap:
            break
    return arr


# --- Uso ---
notas = [5, 2, 8, 1, 9, 3, 7]

# Nuestra versión
ordenada = bubble_sort(notas)
print(ordenada)                            # [1, 2, 3, 5, 7, 8, 9]

# La versión de Python (usa Timsort, mucho más rápido)
copia = notas[:]                           # copia para no romper el original
copia.sort()
print(copia)                               # [1, 2, 3, 5, 7, 8, 9]

# Descendente
copia.sort(reverse=True)
print(copia)                               # [9, 8, 7, 5, 3, 2, 1]

# Ordenar por criterio (ej. por longitud del string)
palabras = ["python", "a", "código", "el"]
palabras.sort(key=len)
print(palabras)                            # ['a', 'el', 'python', 'código']
