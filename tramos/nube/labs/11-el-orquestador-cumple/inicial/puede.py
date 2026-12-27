"""Contesta si la API acepta un pedido, mirando solo los roles. Ya está hecho: no hace falta cambiarlo.

Uso: python3 puede.py ARCHIVO CUENTA VERBO RECURSO ESPACIO
"""
import json
import pathlib
import sys

CLASES = {"Namespace", "ServiceAccount", "Secret", "Role", "ClusterRole", "RoleBinding", "ClusterRoleBinding"}
SIN_ESPACIO = {"Namespace", "ClusterRole", "ClusterRoleBinding"}


def cargar(ruta):
    """Devuelve los objetos del archivo. Si trae algo que la clase no mira, avisa en vez de callarse."""
    datos = json.loads(pathlib.Path(ruta).read_text(encoding="utf-8"))
    objetos = datos.get("items") if isinstance(datos, dict) else None
    if not isinstance(objetos, list) or not all(isinstance(objeto, dict) for objeto in objetos):
        raise ValueError("no lo puedo evaluar: falta la lista items")
    espacios = {objeto.get("metadata", {}).get("name") for objeto in objetos if objeto.get("kind") == "Namespace"}
    vistos = set()
    for objeto in objetos:
        clase, datos_propios = objeto.get("kind"), objeto.get("metadata", {})
        nombre, espacio = datos_propios.get("name"), datos_propios.get("namespace")
        if clase not in CLASES or not nombre:
            raise ValueError(f"no lo puedo evaluar: {clase} {nombre}")
        if clase in SIN_ESPACIO and espacio:
            raise ValueError(f"{clase} {nombre} no lleva namespace")
        if clase not in SIN_ESPACIO and espacio not in espacios:
            raise ValueError(f"{clase} {nombre} está en el espacio {espacio}, que no está creado: falta su Namespace")
        if (clase, espacio, nombre) in vistos:
            raise ValueError(f"{clase} {nombre} está dos veces en {espacio or 'el clúster'}")
        vistos.add((clase, espacio, nombre))
        for regla in objeto.get("rules", []):
            if set(regla) != {"apiGroups", "resources", "verbs"}:
                raise ValueError(f"no lo puedo evaluar: una regla de {nombre} tiene otros campos")
    for objeto in objetos:
        if objeto["kind"].endswith("Binding"):
            espacio, rol = objeto["metadata"].get("namespace"), objeto["roleRef"]
            if (rol["kind"], None if rol["kind"] == "ClusterRole" else espacio, rol["name"]) not in vistos:
                raise ValueError(f"{objeto['metadata']['name']} nombra el {rol['kind']} {rol['name']}, que no está en {espacio or 'el clúster'}")
    return objetos


def es_la_cuenta(sujeto, cuenta):
    """Una cuenta es (nombre, espacio). Las personas no tienen espacio."""
    return (sujeto["name"], sujeto.get("namespace") if sujeto["kind"] == "ServiceAccount" else None) == cuenta


def roles_que_lo_dan(objetos, cuenta, verbo, recurso, espacio):
    """Los roles que permiten el pedido. Alcanza con uno: no hay reglas que prohíban."""
    dan = []
    for atadura in objetos:
        if not atadura["kind"].endswith("Binding") or not any(es_la_cuenta(uno, cuenta) for uno in atadura.get("subjects", [])):
            continue
        # Un RoleBinding vale en su espacio, también si nombra un ClusterRole. Un ClusterRoleBinding vale en todos.
        if atadura["kind"] == "RoleBinding" and atadura["metadata"]["namespace"] != espacio:
            continue
        for rol in objetos:
            mismo = (rol["kind"], rol["metadata"]["name"]) == (atadura["roleRef"]["kind"], atadura["roleRef"]["name"])
            if not mismo or rol["metadata"].get("namespace", espacio) != espacio:
                continue
            if any(set(regla["apiGroups"]) & {"", "*"} and set(regla["resources"]) & {recurso, "*"} and set(regla["verbs"]) & {verbo, "*"}
                   for regla in rol["rules"]):
                dan.append(rol["metadata"]["name"])
    return dan


def cuentas(objetos):
    """Todas las cuentas del archivo: las de servicio y las personas que nombra alguna atadura."""
    de_servicio = {(uno["metadata"]["name"], uno["metadata"]["namespace"]) for uno in objetos if uno["kind"] == "ServiceAccount"}
    personas = {(sujeto["name"], None) for uno in objetos for sujeto in uno.get("subjects", []) if sujeto["kind"] == "User"}
    return de_servicio | personas


def main():
    if len(sys.argv) != 6:
        sys.exit("Uso: python3 puede.py ARCHIVO CUENTA VERBO RECURSO ESPACIO")
    ruta, nombre, verbo, recurso, espacio = sys.argv[1:]
    try:
        objetos = cargar(ruta)
    except (OSError, ValueError) as error:
        sys.exit(f"{ruta}: {error}")
    elegidas = sorted((una for una in cuentas(objetos) if una[0] == nombre), key=str)
    if not elegidas:
        sys.exit(f"No hay ninguna cuenta que se llame {nombre}")
    if espacio not in {uno["metadata"]["name"] for uno in objetos if uno["kind"] == "Namespace"}:
        sys.exit(f"No hay ningún espacio que se llame {espacio}")
    for cuenta in elegidas:
        dan = roles_que_lo_dan(objetos, cuenta, verbo, recurso, espacio)
        print(f"sí: lo da {', '.join(dan)}" if dan else "no: ningún rol lo da")


if __name__ == "__main__":
    main()
