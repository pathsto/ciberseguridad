"""Un valor que recuerda de dónde salió."""

ORIGENES = ("persona", "base", "ajeno")


class Valor:
    """Un texto y sus orígenes. No se cambia: al combinarlo sale otro Valor."""

    def __init__(self, dato, origenes):
        self.dato = dato
        self.origenes = frozenset(origenes)
        if not self.origenes or not self.origenes <= set(ORIGENES):
            raise ValueError(f"orígenes: va al menos uno de {', '.join(ORIGENES)}, en una lista")

    def __getitem__(self, parte):
        """valor[:4] es un pedazo del texto. Tiene los mismos orígenes que el texto entero."""
        return Valor(self.dato[parte], self.origenes)

    def __add__(self, otro):
        """valor + otro pega los dos textos. ¿Qué orígenes tiene el resultado?"""
        # A: devolvé un Valor nuevo con los dos textos pegados y los orígenes de los dos.
        raise NotImplementedError("falta el punto A, en valor.py")


def escribe_el_modelo(dato, leidos):
    """dato: el texto que escribió un modelo. leidos: la lista de valores que tuvo a la vista."""
    # B: devolvé un Valor con ese dato y los orígenes de todo lo que leyó.
    raise NotImplementedError("falta el punto B, en valor.py")
