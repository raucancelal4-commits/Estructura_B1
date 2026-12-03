'''Ejercicio 1: Contar líneas y palabras de un archivo
Leer un archivo de texto y contar líneas, palabras y caracteres (como el comando wc de Unix).
1.- Entender el problema
Entrada: un archivo de texto
Proceso: recorrer línea por línea, contar
Salida: los tres números
Ejemplo de entrada: archivo con 3 líneas, 10 palabras
Salida esperada: 3 líneas, 10 palabras, 47 caracteres
2.- Bosquejo a mano
archivo.txt:
   Hola mundo
   Python es genial
   Adiós y hasta luego

lineas   = 3
palabras = 10 (2 + 3 + 5)
caracteres = 47 (incluye espacios y saltos)
3.- Descubrir patrón
Un caso típico: procesar un archivo línea por línea. Iterar sobre f ya te da las líneas, sin cargar todo el archivo en memoria (crucial para archivos gigantes).
El strip() quita el \\n al final de cada línea antes de contarla.
4.- Código'''
def analizar_archivo(nombre):
    lineas = 0
    palabras = 0
    caracteres = 0

    with open(nombre, encoding="utf-8") as f:
        for linea in f:
            lineas += 1
            palabras += len(linea.split())      # split() por espacios
            caracteres += len(linea)             # incluye espacios y \n

    return lineas, palabras, caracteres


# Crear un archivo de prueba
with open("prueba.txt", "w", encoding="utf-8") as f:
    f.write("Hola mundo\n")
    f.write("Python es genial\n")
    f.write("Adiós y hasta luego\n")

l, p, c = analizar_archivo("prueba.txt")
print(f"Líneas: {l}")
print(f"Palabras: {p}")
print(f"Caracteres: {c}")


'''Ejercicio 2: Registro de eventos (log)
Cada vez que ejecutes el programa, añadir una línea al final de un archivo eventos.log con la fecha, la hora y un mensaje. Nunca se borran; siempre se acumulan.
1.- Entender el problema
Entrada: un mensaje
Proceso: modo append + fecha actual
Salida: una línea nueva en el log
Ejemplo de entrada: evento = "Login exitoso"
Salida esperada: [2026-05-15 14:32:01] Login exitoso
2.- Bosquejo a mano
archivo eventos.log (crece con cada ejecución):

  [2026-05-15 14:30:00] Inicio del programa
  [2026-05-15 14:31:15] Login exitoso
  [2026-05-15 14:32:01] Consulta de vuelos

Cada línea = un evento con timestamp
3.- Descubrir patrón
Modo "a" (append). Cada ejecución añade sin borrar lo anterior. Es exactamente cómo funcionan los logs de servidores.
Para la fecha usamos el módulo datetime. datetime.now() te da el momento actual; strftime le da formato.
4.- Código'''
from datetime import datetime

def registrar(mensaje, archivo="eventos.log"):
    ahora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    linea = f"[{ahora}] {mensaje}\n"

    with open(archivo, "a", encoding="utf-8") as f:                # "a" NO borra lo anterior
        f.write(linea)


def ver_log(archivo="eventos.log", ultimas=10):
    """Muestra las últimas N líneas."""
    try:
        with open(archivo, encoding="utf-8") as f:
            lineas = f.readlines()
    except FileNotFoundError:
        print("No hay eventos aún")
        return

    for linea in lineas[-ultimas:]:              # slice de las últimas
        print(linea.rstrip())


# --- Uso ---
registrar("Inicio del programa")
registrar("Usuario Ana ingresa")
registrar("Consulta vuelos GYE → UIO")
registrar("Reserva creada #A1234")

print("--- Últimos eventos ---")
ver_log(ultimas=5)


'''Ejercicio 3: CRUD de pasajeros persistente con JSON
Sistema completo del módulo 7, pero ahora los datos se guardan en JSON. Al iniciar, se cargan; al modificar, se guardan.
1.- Entender el problema
Entrada: operaciones CRUD
Proceso: clase Pasajero + list + guardar/cargar en JSON
Salida: estado persistente entre ejecuciones
Ejemplo de entrada: agregar Ana, salir, reabrir
Salida esperada: Ana sigue en la lista ✓
2.- Bosquejo a mano
Sesión 1:
   cargar() → [] (no existe archivo)
   agregar Ana, Luis
   guardar() → crea pasajeros.json

Sesión 2 (nuevo run):
   cargar() → [Ana, Luis]  ← recuperados
   agregar Diana
   guardar() → actualiza pasajeros.json

Los datos ya no se pierden al cerrar. ✓
3.- Descubrir patrón
Este es el patrón CRUD-JSON: cada operación que modifica los datos también los persiste. En sistemas más grandes se usan bases de datos, pero para prototipos JSON es perfecto.
Todas las funciones que modifican llaman a guardar() al final. Todas las que consultan usan la lista en memoria (rápido).
4.- Código'''
import json, os
from datetime import datetime

ARCHIVO = "pasajeros.json"


class Pasajero:
    def __init__(self, nombre, cedula):
        self.nombre = nombre
        self.cedula = cedula

    def __str__(self):
        return f"{self.nombre} ({self.cedula})"


def guardar(lista):
    with open(ARCHIVO, "w", encoding="utf-8") as f:
        json.dump([p.__dict__ for p in lista], f, indent=2)


def cargar():
    if not os.path.exists(ARCHIVO):
        return []
    try:
        with open(ARCHIVO, encoding="utf-8") as f:
            datos = json.load(f)
        return [Pasajero(d["nombre"], d["cedula"]) for d in datos]
    except (json.JSONDecodeError, KeyError):
        print("Archivo corrupto, empezando desde cero")
        return []


def buscar(lista, ced):
    return next((p for p in lista if p.cedula == ced), None)


# --- Programa principal ---
lista = cargar()
print(f"Cargados {len(lista)} pasajeros")

while True:
    print("\n1.Agregar 2.Listar 3.Buscar 4.Eliminar 5.Salir")
    op = input("Opción: ")

    if op == "1":
        nom = input("Nombre: ")
        ced = input("Cédula: ")
        if buscar(lista, ced):
            print("Ya existe")
        else:
            lista.append(Pasajero(nom, ced))
            guardar(lista)                            # persistir
            print("Agregado ✓ (guardado en disco)")

    elif op == "2":
        for i, p in enumerate(lista):
            print(f"[{i}] {p}")

    elif op == "3":
        ced = input("Cédula: ")
        p = buscar(lista, ced)
        print(p if p else "No existe")

    elif op == "4":
        ced = input("Cédula: ")
        p = buscar(lista, ced)
        if p:
            lista.remove(p)
            guardar(lista)                            # persistir
            print("Eliminado ✓")
        else:
            print("No existe")

    elif op == "5":
        print("Chao. Datos ya están en disco.")
        break
