'''P1: Duplicar archivo (copia)
Función copiar(origen, destino) que lea un archivo y escriba una copia con otro nombre.
Entrada: origen='a.txt', destino='b.txt'
Salida esperada: b.txt contiene lo mismo que a.txt'''
def copiar(origen, destino):
    with open(origen, encoding="utf-8") as f_in:
        with open(destino, "w", encoding="utf-8") as f_out:
            f_out.write(f_in.read())

# Uso
# Se crea un archivo de prueba para poder copiarlo
with open("prueba.txt", "w", encoding="utf-8") as f:
    f.write("Hola mundo\nPython es genial\nEstructuras de datos\n")
copiar("prueba.txt", "prueba_copia.txt")


'''P2: Contar apariciones de una palabra
Función contar_palabra(archivo, palabra) que retorne cuántas veces aparece la palabra (case-insensitive).
Entrada: contar_palabra('texto.txt', 'python')
Salida esperada: 3'''
def contar_palabra(archivo, palabra):
    palabra = palabra.lower()
    total = 0
    with open(archivo, encoding="utf-8") as f:
        for linea in f:
            for token in linea.lower().split():
                # limpio signos de puntuación básicos
                limpio = token.strip(".,;:!?\"'()")
                if limpio == palabra:
                    total += 1
    return total


'''P3: Convertir list de dicts a CSV
Función que reciba una lista de diccionarios y la escriba como CSV (header + una fila por dict).
Entrada: lista de 3 pasajeros
Salida esperada: archivo.csv con 4 líneas'''
import csv

def a_csv(datos, archivo):
    if not datos:
        return
    with open(archivo, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=datos[0].keys())
        writer.writeheader()
        writer.writerows(datos)

# Uso
pasajeros = [
    {"nombre": "Ana", "cedula": "0912"},
    {"nombre": "Luis", "cedula": "0987"},
    {"nombre": "Diana", "cedula": "0923"},
]
a_csv(pasajeros, "pasajeros.csv")


'''P4: Backup con timestamp
Función backup(archivo) que copie el archivo con un nombre que incluye la fecha y hora: pasajeros_2026-05-15_14-32-01.json.
Entrada: backup('pasajeros.json')
Salida esperada: backup creado'''
import shutil
from datetime import datetime

def backup(archivo):
    ts = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    # Separar nombre y extensión
    base, ext = archivo.rsplit(".", 1) if "." in archivo else (archivo, "")
    destino = f"{base}_{ts}.{ext}" if ext else f"{base}_{ts}"
    shutil.copy(archivo, destino)
    print(f"Backup creado: {destino}")
    return destino

backup("pasajeros.json")
