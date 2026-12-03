'''P1: Ctrl+Z de acciones
Programa que use una pila para historial: opciones «Hacer acción», «Deshacer», «Ver historial».
Entrada: hacer A, hacer B, deshacer
Salida esperada: Historial: [A]'''
from collections import deque

historial = deque()

while True:
    print("\n1.Hacer 2.Deshacer 3.Ver historial 4.Salir")
    op = input("Opción: ")

    if op == "1":
        accion = input("Descripción: ")
        historial.append(accion)
        print(f"Hecho: {accion}")

    elif op == "2":
        if not historial:
            print("Nada que deshacer")
        else:
            deshecha = historial.pop()
            print(f"Deshecho: {deshecha}")

    elif op == "3":
        if not historial:
            print("(vacío)")
        else:
            for i, a in enumerate(historial):
                print(f"  {i+1}. {a}")

    elif op == "4":
        break


'''P2: Invertir orden de palabras en una frase
Usar una pila para invertir el ORDEN de las palabras (no las letras).
Entrada: s = "Hola Mundo desde Python"
Salida esperada: Python desde Mundo Hola'''
from collections import deque

def invertir_palabras(frase):
    pila = deque()
    for palabra in frase.split():
        pila.append(palabra)

    resultado = []
    while pila:
        resultado.append(pila.pop())
    return " ".join(resultado)


print(invertir_palabras("Hola Mundo desde Python"))
# Python desde Mundo Hola


'''P3: ¿Es palíndromo?
Verificar si una palabra es palíndromo (se lee igual al derecho y al revés): «reconocer», «ana».
Entrada: s = "reconocer"
Salida esperada: Sí, es palíndromo'''
from collections import deque

def es_palindromo(s):
    s = s.lower().replace(" ", "")     # normaliza
    pila = deque()

    # Apila la mitad izquierda
    mitad = len(s) // 2
    for i in range(mitad):
        pila.append(s[i])

    # Compara con la mitad derecha (saltando el central si len es impar)
    inicio_der = mitad + (1 if len(s) % 2 == 1 else 0)
    for i in range(inicio_der, len(s)):
        if pila.pop() != s[i]:
            return False
    return True


for p in ["ana", "reconocer", "python", "anita lava la tina"]:
    print(f"{p!r}: {es_palindromo(p)}")


'''P4: Evaluar expresión postfija
En notación postfija («polaca inversa»), los operadores van después: 3 4 + = 7. Evalúa una expresión como 3 4 + 5 * = 35.
Entrada: "3 4 + 5 *"
Salida esperada: 35'''
from collections import deque

def evaluar_postfija(expr):
    pila = deque()
    for token in expr.split():
        if token in "+-*/":
            b = pila.pop()      # OJO al orden: b sale primero
            a = pila.pop()
            if token == "+": pila.append(a + b)
            elif token == "-": pila.append(a - b)
            elif token == "*": pila.append(a * b)
            elif token == "/": pila.append(a / b)
        else:
            pila.append(int(token))
    return pila.pop()


print(evaluar_postfija("3 4 +"))         # 7
print(evaluar_postfija("3 4 + 5 *"))     # 35
print(evaluar_postfija("5 1 2 + 4 * + 3 -"))  # 14
