"""Muestra la orden que arma cada función y qué pasa al ejecutarla. No necesita Flask.

Cada caso usa una base y una carpeta nuevas, temporales. Pide siempre la cuenta de Ana,
que tiene las reparaciones 1, 3 y 5.
"""
import sqlite3
import subprocess
import tempfile
from pathlib import Path

from taller import consultas, etiquetas
from taller.datos import conectar, crear

ANA = 1

BUSQUEDAS = [
    "Rivas",
    # Agregá acá los tuyos.
]
ORDENES = [
    "costo",
]
FILTROS = [
    "carga",
]
PROPUESTAS = [
    {"campo": "costo", "operador": "<", "valor": "10000"},
]
TITULOS = [
    "Zumba un poco",
]


class Conexion(sqlite3.Connection):
    """Una conexión que muestra cada SELECT de reparaciones antes de ejecutarlo."""

    def execute(self, consulta, valores=()):
        if "FROM reparaciones" in consulta:
            print("   orden:  ", consulta.partition("reparaciones ")[2])
            print("   valores:", tuple(valores) if not isinstance(valores, dict) else valores)
        return super().execute(consulta, valores)


def listar(nombre, funcion, datos):
    print(f"== {nombre}")
    for dato in datos:
        print("dato:", dato)
        with tempfile.TemporaryDirectory() as carpeta:
            crear(Path(carpeta) / "prueba.db")
            con = conectar(Path(carpeta) / "prueba.db", factory=Conexion)
            try:
                filas = funcion(con, ANA, dato)
                print("   filas:  ", [fila["id"] for fila in filas])
            except (sqlite3.Error, sqlite3.Warning, ValueError, KeyError) as error:
                print("   error:  ", type(error).__name__, error)
            finally:
                con.close()


def filtro_guardado(con, cuenta_id, texto):
    return consultas.aplicar_filtro(con, cuenta_id, consultas.guardar_filtro(con, cuenta_id, texto))


def etiquetar(titulos):
    print("== etiqueta")
    ejecutar = subprocess.run

    def mostrar(orden, *args, **kwargs):
        print("   orden:  ", str(orden).replace(etiquetas.sys.executable, "python3")
              .replace(etiquetas.PROGRAMA, "etiquetador.py"))
        return ejecutar(orden, *args, **kwargs)

    subprocess.run = mostrar
    try:
        for titulo in titulos:
            print("dato:", titulo)
            with tempfile.TemporaryDirectory() as carpeta:
                try:
                    etiquetas.imprimir(5, titulo, carpeta)
                except subprocess.CalledProcessError as error:
                    print("   error:  ", (error.stderr or "").strip().splitlines()[-1:])
                hoja = Path(carpeta) / "etiquetas.txt"
                renglones = hoja.read_text("utf-8").splitlines() if hoja.exists() else []
                print("   etiquetas:", len(renglones), renglones[:1])
                print("   archivos: ", sorted(a.name for a in Path(carpeta).iterdir()))
    finally:
        subprocess.run = ejecutar


if __name__ == "__main__":
    listar("búsqueda", consultas.buscar, BUSQUEDAS)
    listar("orden", consultas.ordenar, ORDENES)
    listar("filtro guardado", filtro_guardado, FILTROS)
    listar("filtro del agente", consultas.filtrar_con_agente, PROPUESTAS)
    etiquetar(TITULOS)
