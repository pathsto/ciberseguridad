"""Lee un Pod y busca sus campos. Ya está hecho: no hace falta cambiarlo. Lo que no está escrito vale None."""
import json
import pathlib


def leer(ruta):
    pod = json.loads(pathlib.Path(ruta).read_text(encoding="utf-8"))
    if not isinstance(pod, dict) or pod.get("kind") != "Pod" or not pod.get("spec", {}).get("containers"):
        raise ValueError("no lo puedo evaluar: no es un Pod con contenedores")
    return pod


def contenedores(pod):
    """Todos los contenedores del Pod, también los que preparan algo antes de arrancar."""
    return [uno for lista in ("initContainers", "containers", "ephemeralContainers") for uno in pod["spec"].get(lista) or []]


def propio(contenedor, campo):
    """Lo que dice el contenedor."""
    return (contenedor.get("securityContext") or {}).get(campo)


def heredado(pod, contenedor, campo):
    """Lo que dice el contenedor y, si no dice nada, lo que dice el Pod."""
    valor = propio(contenedor, campo)
    return valor if valor is not None else (pod["spec"].get("securityContext") or {}).get(campo)


def sacadas(contenedor):
    """La lista de capabilities que el contenedor saca. Si no saca ninguna, está vacía."""
    return (propio(contenedor, "capabilities") or {}).get("drop") or []


def tipo_de_filtro(pod, contenedor):
    """El tipo del filtro de llamadas al sistema, o None si nadie lo eligió."""
    return (heredado(pod, contenedor, "seccompProfile") or {}).get("type")
