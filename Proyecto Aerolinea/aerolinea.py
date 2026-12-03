'''Proyecto integrador — Sistema de gestión de aerolínea
Usa todas las estructuras del curso:
  - Clases (Pasajero, Vuelo, Reserva)          -> POO
  - list + JSON (aerolinea.json)               -> CRUD y persistencia
  - Pila (deque) para deshacer                 -> LIFO
  - Cola (deque) por vuelo para lista de espera -> FIFO
  - BST por id de vuelo                        -> búsqueda O(log n)
  - Grafo de ciudades + BFS                    -> ruta con menos escalas
'''
import json
import os
from collections import deque


# ============================================================
# FASE 1 — Clases del dominio (POO)
# ============================================================
class Pasajero:
    def __init__(self, nombre, cedula):
        self.nombre = nombre
        self.cedula = cedula
        self.millas = 0

    def __str__(self):
        return f"{self.nombre} ({self.cedula}) - {self.millas} millas"


class Vuelo:
    def __init__(self, id_vuelo, origen, destino, capacidad):
        self.id = id_vuelo
        self.origen = origen
        self.destino = destino
        self.capacidad = capacidad
        self.reservados = 0

    def asientos_libres(self):
        return self.capacidad - self.reservados

    def esta_lleno(self):
        return self.reservados >= self.capacidad

    def __str__(self):
        return (f"#{self.id} {self.origen}→{self.destino} "
                f"({self.reservados}/{self.capacidad})")


class Reserva:
    def __init__(self, codigo, cedula_pasajero, id_vuelo):
        self.codigo = codigo
        self.cedula_pasajero = cedula_pasajero
        self.id_vuelo = id_vuelo

    def __str__(self):
        return f"Reserva {self.codigo}: pasajero {self.cedula_pasajero} en vuelo #{self.id_vuelo}"


# ============================================================
# FASE 2 — CRUD básico con list + JSON (persistencia)
# ============================================================
ARCHIVO = "aerolinea.json"


def guardar_todo(pasajeros, vuelos, reservas):
    """Serializa las tres colecciones en un JSON."""
    datos = {
        "pasajeros": [p.__dict__ for p in pasajeros],
        "vuelos":    [v.__dict__ for v in vuelos],
        "reservas":  [r.__dict__ for r in reservas],
    }
    with open(ARCHIVO, "w", encoding="utf-8") as f:
        json.dump(datos, f, indent=2, ensure_ascii=False)


def cargar_todo():
    """Retorna (pasajeros, vuelos, reservas)."""
    if not os.path.exists(ARCHIVO):
        return [], [], []
    try:
        with open(ARCHIVO, encoding="utf-8") as f:
            d = json.load(f)
    except (json.JSONDecodeError, KeyError):
        return [], [], []

    pasajeros = [Pasajero(p["nombre"], p["cedula"]) for p in d.get("pasajeros", [])]
    for p, orig in zip(pasajeros, d.get("pasajeros", [])):
        p.millas = orig.get("millas", 0)

    vuelos = []
    for v in d.get("vuelos", []):
        vv = Vuelo(v["id"], v["origen"], v["destino"], v["capacidad"])
        vv.reservados = v.get("reservados", 0)
        vuelos.append(vv)

    reservas = [Reserva(r["codigo"], r["cedula_pasajero"], r["id_vuelo"])
                for r in d.get("reservas", [])]

    return pasajeros, vuelos, reservas


def buscar_pasajero(pasajeros, ced):
    return next((p for p in pasajeros if p.cedula == ced), None)

def buscar_vuelo(vuelos, id_v):
    return next((v for v in vuelos if v.id == id_v), None)


# ============================================================
# FASE 3 — Historial (pila) y lista de espera (cola)
# ============================================================
# --- HISTORIAL (pila global de acciones) ---
historial = deque()          # cada acción: dict con qué se hizo, para poder deshacer

def registrar_accion(tipo, datos):
    historial.append({"tipo": tipo, "datos": datos})

def deshacer(pasajeros, vuelos, reservas):
    if not historial:
        print("Nada que deshacer")
        return
    accion = historial.pop()
    tipo, datos = accion["tipo"], accion["datos"]

    if tipo == "reservar":
        # Deshacer una reserva: quitarla de la lista y decrementar el vuelo
        codigo = datos["codigo"]
        reservas[:] = [r for r in reservas if r.codigo != codigo]
        v = buscar_vuelo(vuelos, datos["id_vuelo"])
        if v:
            v.reservados = max(0, v.reservados - 1)
        print(f"Deshecha la reserva {codigo}")

    elif tipo == "agregar_pasajero":
        pasajeros[:] = [p for p in pasajeros if p.cedula != datos["cedula"]]
        print(f"Deshecho: pasajero {datos['cedula']} eliminado")


# --- LISTA DE ESPERA (una cola por vuelo) ---
lista_espera = {}            # id_vuelo → deque de cédulas

def encolar_espera(id_vuelo, cedula):
    lista_espera.setdefault(id_vuelo, deque()).append(cedula)
    print(f"En espera para vuelo {id_vuelo}. Puesto: {len(lista_espera[id_vuelo])}")

def procesar_espera(id_vuelo, vuelos, pasajeros, reservas):
    """Al liberarse un asiento, atender al primero en espera."""
    if id_vuelo not in lista_espera or not lista_espera[id_vuelo]:
        return
    ced = lista_espera[id_vuelo].popleft()
    p = buscar_pasajero(pasajeros, ced)
    v = buscar_vuelo(vuelos, id_vuelo)
    if p and v and not v.esta_lleno():
        codigo = f"AUTO-{len(reservas)+1:04d}"
        reservas.append(Reserva(codigo, ced, id_vuelo))
        v.reservados += 1
        print(f"✓ Reserva automática {codigo} para {p.nombre} desde lista de espera")


# ============================================================
# FASE 4 — BST (búsqueda de vuelo) y grafo (rutas)
# ============================================================
class NodoArbol:
    def __init__(self, vuelo):
        self.vuelo = vuelo                       # guarda el objeto Vuelo entero
        self.izq = None
        self.der = None


class ArbolVuelos:
    """BST indexado por id_vuelo."""
    def __init__(self):
        self.raiz = None

    def insertar(self, vuelo):
        self.raiz = self._ins(self.raiz, vuelo)

    def _ins(self, nodo, vuelo):
        if nodo is None:
            return NodoArbol(vuelo)
        if vuelo.id < nodo.vuelo.id:
            nodo.izq = self._ins(nodo.izq, vuelo)
        elif vuelo.id > nodo.vuelo.id:
            nodo.der = self._ins(nodo.der, vuelo)
        return nodo

    def buscar(self, id_v):
        return self._busc(self.raiz, id_v)

    def _busc(self, nodo, id_v):
        if nodo is None:
            return None
        if id_v == nodo.vuelo.id:
            return nodo.vuelo
        if id_v < nodo.vuelo.id:
            return self._busc(nodo.izq, id_v)
        return self._busc(nodo.der, id_v)


class RedRutas:
    """Grafo no dirigido de ciudades."""
    def __init__(self):
        self.ady = {}

    def agregar_ruta(self, ciudad_a, ciudad_b):
        self.ady.setdefault(ciudad_a, set()).add(ciudad_b)
        self.ady.setdefault(ciudad_b, set()).add(ciudad_a)

    def camino_mas_corto(self, origen, destino):
        """BFS. Retorna lista de ciudades del camino o None."""
        if origen == destino:
            return [origen]
        anterior = {origen: None}
        cola = deque([origen])
        while cola:
            actual = cola.popleft()
            for vecino in self.ady.get(actual, []):
                if vecino not in anterior:
                    anterior[vecino] = actual
                    if vecino == destino:
                        # Reconstruir camino
                        camino = [destino]
                        while anterior[camino[-1]] is not None:
                            camino.append(anterior[camino[-1]])
                        return list(reversed(camino))
                    cola.append(vecino)
        return None


# ============================================================
# FASE 5 — Menú principal integrado
# ============================================================
def menu():
    pasajeros, vuelos, reservas = cargar_todo()

    # BST y grafo se reconstruyen al arrancar (no se serializan)
    arbol = ArbolVuelos()
    for v in vuelos:
        arbol.insertar(v)

    red = RedRutas()
    for v in vuelos:
        red.agregar_ruta(v.origen, v.destino)

    print(f"Sistema iniciado — {len(pasajeros)} pasajeros, {len(vuelos)} vuelos, "
          f"{len(reservas)} reservas")

    while True:
        print("\n=== SISTEMA AEROLÍNEA ===")
        print("1. Agregar pasajero")
        print("2. Agregar vuelo")
        print("3. Reservar (usa lista de espera si vuelo lleno)")
        print("4. Buscar vuelo por ID (con BST)")
        print("5. Ruta entre ciudades (grafo)")
        print("6. Ver reservas")
        print("7. Deshacer última acción")
        print("8. Salir")
        op = input("Opción: ")

        if op == "1":
            nom = input("Nombre: ")
            ced = input("Cédula: ")
            if buscar_pasajero(pasajeros, ced):
                print("Ya existe"); continue
            pasajeros.append(Pasajero(nom, ced))
            registrar_accion("agregar_pasajero", {"cedula": ced})
            guardar_todo(pasajeros, vuelos, reservas)
            print("✓ Agregado")

        elif op == "2":
            id_v = input("ID vuelo (número): ")
            try:
                id_v = int(id_v)
            except ValueError:
                print("Inválido"); continue
            org = input("Origen: ")
            dst = input("Destino: ")
            cap = int(input("Capacidad: "))
            v = Vuelo(id_v, org, dst, cap)
            vuelos.append(v)
            arbol.insertar(v)
            red.agregar_ruta(org, dst)
            guardar_todo(pasajeros, vuelos, reservas)
            print("✓ Vuelo agregado")

        elif op == "3":
            ced = input("Cédula pasajero: ")
            id_v = int(input("ID vuelo: "))
            p = buscar_pasajero(pasajeros, ced)
            v = arbol.buscar(id_v)
            if not p or not v:
                print("Pasajero o vuelo no existe"); continue
            if v.esta_lleno():
                encolar_espera(id_v, ced)
            else:
                codigo = f"R-{len(reservas)+1:04d}"
                reservas.append(Reserva(codigo, ced, id_v))
                v.reservados += 1
                registrar_accion("reservar",
                                 {"codigo": codigo, "id_vuelo": id_v})
                guardar_todo(pasajeros, vuelos, reservas)
                print(f"✓ Reserva {codigo} creada")

        elif op == "4":
            id_v = int(input("ID a buscar: "))
            v = arbol.buscar(id_v)
            print(v if v else "No existe")

        elif op == "5":
            org = input("Origen: ")
            dst = input("Destino: ")
            camino = red.camino_mas_corto(org, dst)
            if camino:
                print(" → ".join(camino))
                print(f"({len(camino)-1} escalas)")
            else:
                print("No hay ruta")

        elif op == "6":
            if not reservas:
                print("(sin reservas)")
            for r in reservas:
                print(r)

        elif op == "7":
            deshacer(pasajeros, vuelos, reservas)
            guardar_todo(pasajeros, vuelos, reservas)

        elif op == "8":
            guardar_todo(pasajeros, vuelos, reservas)
            print("Guardado. Adiós.")
            break


if __name__ == "__main__":
    menu()

