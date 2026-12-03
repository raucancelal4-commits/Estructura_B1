'''Ejercicio 1: Invertir una cadena con pila
Usar una pila para invertir una cadena de texto.
1.- Entender el problema
Entrada: una cadena
Proceso: empujar cada letra a la pila, luego desapilar hasta vaciarla
Salida: la cadena al revés
Ejemplo de entrada: s = "Python"
Salida esperada: nohtyP
2.- Bosquejo a mano
s = "Python"

Push cada letra:
  push('P') → [P]
  push('y') → [P, y]
  ...
  push('n') → [P, y, t, h, o, n]  (tope=n)

Pop y concatenar:
  pop() = n → "n"
  pop() = o → "no"
  ...
  resultado: "nohtyP" ✓
3.- Descubrir patrón
Este es el ejemplo clásico. Muestra el corazón del LIFO: lo primero que entró (P) sale al final, lo último que entró (n) sale primero.
Nota que Python tiene s[::-1] que hace lo mismo en una línea, pero el ejercicio busca entender la pila.
4.- Código'''
from collections import deque

def invertir_con_pila(s):
    pila = deque()
    # Fase 1: apilar todas las letras
    for letra in s:
        pila.append(letra)
    # Fase 2: desapilar formando la salida
    resultado = ""
    while pila:
        resultado += pila.pop()
    return resultado


print(invertir_con_pila("Python"))    # nohtyP
print(invertir_con_pila("Hola"))      # aloH

# Comparación con la versión pythonic
print("Python"[::-1])                 # nohtyP (una línea)


'''Ejercicio 2: Verificar paréntesis balanceados
Dada una expresión con paréntesis, corchetes y llaves, verificar que estén correctamente balanceados y anidados.
1.- Entender el problema
Entrada: una cadena con símbolos
Proceso: usar una pila: apilar aperturas, al cerrar comprobar match
Salida: True si está balanceado, False si no
Ejemplo de entrada: s = "({[]})"
Salida esperada: True
2.- Bosquejo a mano
"({[]})"

( → push  → pila: [(]
{ → push  → pila: [(, {]
[ → push  → pila: [(, {, []
] → pop [ → match ✓ → pila: [(, {]
} → pop { → match ✓ → pila: [(]
) → pop ( → match ✓ → pila: []

Pila vacía al final → balanceado ✓

Ejemplo malo: "({[)]}"
[ → push, ) → pop [ → NO match → False
3.- Descubrir patrón
Este es el uso clásico de la pila. La idea: cada vez que veo una apertura la apilo; cada vez que veo un cierre, el tope de la pila debe ser su pareja.
Al final la pila debe quedar vacía. Si sobra algo, hay una apertura sin cerrar.
4.- Código'''
from collections import deque

def paren_balanceado(s):
    pila = deque()
    parejas = {")": "(", "]": "[", "}": "{"}   # cierre → apertura

    for ch in s:
        if ch in "([{":
            # Es apertura, la apilo
            pila.append(ch)
        elif ch in ")]}":
            # Es cierre, tope debe ser su pareja
            if not pila or pila.pop() != parejas[ch]:
                return False

    # Al final: si sobra algo en la pila, hay aperturas sin cerrar
    return len(pila) == 0


# Pruebas
tests = ["()", "({[]})", "()[]{}", "(]", "({[)]}", "((("]
for t in tests:
    print(f"{t!r:15} → {paren_balanceado(t)}")


'''Ejercicio 3: Decimal a binario con pila
Convertir un número decimal a binario usando el algoritmo de divisiones sucesivas por 2. Los residuos se apilan y al final se leen al revés (desapilando).
1.- Entender el problema
Entrada: un entero positivo
Proceso: dividir sucesivamente entre 2, apilar residuos, luego desapilar
Salida: el número en binario
Ejemplo de entrada: n = 13
Salida esperada: 1101
2.- Bosquejo a mano
13 / 2 = 6, sobra 1 → push 1  pila: [1]
 6 / 2 = 3, sobra 0 → push 0  pila: [1, 0]
 3 / 2 = 1, sobra 1 → push 1  pila: [1, 0, 1]
 1 / 2 = 0, sobra 1 → push 1  pila: [1, 0, 1, 1]

Ahora desapilo: 1, 1, 0, 1 → "1101" ✓
3.- Descubrir patrón
El algoritmo funciona porque los residuos se generan del bit menos significativo al más significativo, pero el binario se lee al revés. La pila es la estructura natural.
Podríamos usar bin(13) — '0b1101' — pero el ejercicio es entender el mecanismo.
4.- Código'''
from collections import deque

def decimal_a_binario(n):
    if n == 0:
        return "0"

    pila = deque()
    while n > 0:
        residuo = n % 2
        pila.append(residuo)
        n = n // 2

    # Desapilar y armar el resultado
    binario = ""
    while pila:
        binario += str(pila.pop())
    return binario


# Pruebas
for n in [0, 1, 5, 13, 100, 255]:
    print(f"{n:4d} → {decimal_a_binario(n)}")

# Verificar con la nativa
print(bin(13))          # 0b1101
