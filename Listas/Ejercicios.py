'''P1: Contar apariciones de un valor
Dada una lista de números y un valor, contar cuántas veces aparece.
Entrada: lista=[1,3,2,3,4,3], v=3
Salida esperada: 3 aparece 3 veces'''
lista = [1, 3, 2, 3, 4, 3, 5]
v = 3

# Manual
count = 0
for x in lista:
    if x == v:
        count += 1
print(f"{v} aparece {count} veces")

# Pythonic
print(f"{v} aparece {lista.count(v)} veces")


'''P2: Invertir una lista
Invertir el orden de una lista sin usar lista.reverse().
Entrada: [1, 2, 3, 4, 5]
Salida esperada: [5, 4, 3, 2, 1]'''
lista = [1, 2, 3, 4, 5]

# Con bucle
invertida = []
for i in range(len(lista) - 1, -1, -1):
    invertida.append(lista[i])
print(invertida)

# Con slicing (pythonic)
print(lista[::-1])

# Con reversed
print(list(reversed(lista)))


'''P3: Números únicos
Dada una lista con posibles duplicados, retornar una lista sin duplicados manteniendo el orden.
Entrada: [1, 3, 2, 3, 4, 1]
Salida esperada: [1, 3, 2, 4]'''
nums = [1, 3, 2, 3, 4, 1, 5, 2]

# Manual (mantiene orden)
unicos = []
for x in nums:
    if x not in unicos:
        unicos.append(x)
print(unicos)                       # [1, 3, 2, 4, 5]

# Rápido (NO mantiene orden)
print(list(set(nums)))

# Rápido MANTENIENDO orden (Python 3.7+)
print(list(dict.fromkeys(nums)))    # [1, 3, 2, 4, 5]


'''P4: Segundo mayor
Encontrar el segundo número más grande de una lista (sin ordenar toda la lista).
Entrada: [5, 2, 9, 7, 9, 3]
Salida esperada: Segundo mayor: 7'''
nums = [5, 2, 9, 7, 9, 3, 8]

# Dos campeones: mayor y segundo
mayor = float("-inf")
segundo = float("-inf")

for n in nums:
    if n > mayor:
        segundo = mayor         # el que era mayor pasa a segundo
        mayor = n
    elif n > segundo and n < mayor:
        segundo = n

print(f"Mayor: {mayor}")
print(f"Segundo: {segundo}")


'''P5: Fusionar dos listas ordenadas
Dadas dos listas ordenadas, fusionarlas en una tercera también ordenada, sin usar sort().
Entrada: a=[1,3,5], b=[2,4,6,8]
Salida esperada: [1, 2, 3, 4, 5, 6, 8]'''
a = [1, 3, 5, 7]
b = [2, 4, 6, 8, 10]

resultado = []
i = j = 0

# Recorremos las dos listas a la par
while i < len(a) and j < len(b):
    if a[i] <= b[j]:
        resultado.append(a[i])
        i += 1
    else:
        resultado.append(b[j])
        j += 1

# Añadimos lo que quede de la más larga
resultado.extend(a[i:])
resultado.extend(b[j:])

print(resultado)                    # [1, 2, 3, 4, 5, 6, 7, 8, 10]
