"""Points out which limits a container lost. It is the only program you complete."""
from leer import SOCKETS, es_del_sistema, origen_de


def revisar(config):
    hallazgos = []  # findings

    # Done: the account goes before the colon. If nobody chose one, it is root.
    cuenta = config["User"].split(":")[0]
    if cuenta in ("", "0", "root"):
        hallazgos.append("root")

    for montaje in config["Binds"]:  # each mount
        origen = origen_de(montaje)  # which part of the machine it is
        # Done: it also counts if the mount ends in :ro.
        if origen in SOCKETS:
            hallazgos.append("socket")
        # COMPLETE 1. If it isn't the socket and es_del_sistema(origen), add "carpeta" (system folder).

    # COMPLETE 2. "red": it uses the machine's network.

    # COMPLETE 3. "privilegiado": it asks for privileged mode.

    # COMPLETE 4. "capability": it adds any capability.

    # COMPLETE 5. "filtro": it turns off the system call filter.

    # COMPLETE 6. "memoria": it has no memory cap.

    return hallazgos
