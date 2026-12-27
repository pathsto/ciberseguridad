"""Two searches in the log. For studying: they don't replace the provider's tools."""
from piezas import archivos_elegidos


def salio_bien(evento):
    """Gap 1. True if the request went through: the event has no errorCode."""
    raise NotImplementedError("gap 1")


def cambios_de_politica(eventos):
    """Gap 2. The list of events that changed a bucket's policy, and went through."""
    raise NotImplementedError("gap 2")


def registros_apagados(eventos):
    """Gap 3. The list of events that switched off a log, all of it or the read log, and went through."""
    raise NotImplementedError("gap 3")
