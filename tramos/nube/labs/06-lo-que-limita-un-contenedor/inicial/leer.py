"""Lee una configuración con los nombres de campo de `docker inspect`. Ya está hecho: no hace falta cambiarlo."""
import json
import pathlib
import posixpath

# Lo que hace Docker cuando la configuración no dice nada.
SI_FALTA = {
    "User": "", "Binds": [], "NetworkMode": "bridge", "Privileged": False, "CapAdd": [], "CapDrop": [],
    "SecurityOpt": [], "ReadonlyRootfs": False, "Tmpfs": {}, "Memory": 0, "PidsLimit": None,
}
SOCKETS = ("/var/run/docker.sock", "/run/docker.sock")
CARPETAS_DEL_SISTEMA = (
    "/", "/bin", "/boot", "/dev", "/etc", "/lib", "/lib64", "/proc", "/root", "/run", "/sbin", "/sys", "/usr",
    "/var/lib/docker", "/var/run",
)


def leer(ruta):
    """Devuelve la configuración con todos los campos. Si trae algo que la clase no mira, avisa en vez de callarse."""
    texto = pathlib.Path(ruta).read_text(encoding="utf-8")
    datos = json.loads(texto)
    if not isinstance(datos, dict):
        raise ValueError("no lo puedo evaluar: tiene que ser un objeto, entre llaves")
    ajenos = sorted(set(datos) - set(SI_FALTA) - {"Name"})
    if ajenos:
        raise ValueError(f"no lo puedo evaluar: {', '.join(ajenos)}")
    config = {"Name": datos.get("Name", pathlib.Path(ruta).stem)}
    for campo, valor in SI_FALTA.items():
        # `docker inspect` escribe null donde nadie eligió nada.
        elegido = valor if datos.get(campo) is None else datos[campo]
        tipos = (int,) if campo in ("Memory", "PidsLimit") else (type(valor),)
        if elegido is not None and (not isinstance(elegido, tipos) or (tipos == (int,) and isinstance(elegido, bool))):
            raise ValueError(f"no lo puedo evaluar: el valor de {campo} no es del tipo que usa Docker")
        config[campo] = elegido
    for campo in ("Binds", "CapAdd", "CapDrop", "SecurityOpt"):
        if not all(isinstance(uno, str) for uno in config[campo]):
            raise ValueError(f"no lo puedo evaluar: en {campo} va una lista de textos")
    return config


def origen_de(montaje):
    """De "/etc/:/origen:ro" devuelve "/etc": qué parte de la máquina se monta."""
    origen = montaje.split(":")[0]
    return posixpath.normpath(origen) if origen.startswith("/") else origen


def es_del_sistema(origen):
    """Dice si una carpeta de la máquina es del sistema, o está adentro de una que lo es."""
    return any(origen == carpeta or (carpeta != "/" and origen.startswith(carpeta + "/")) for carpeta in CARPETAS_DEL_SISTEMA)
