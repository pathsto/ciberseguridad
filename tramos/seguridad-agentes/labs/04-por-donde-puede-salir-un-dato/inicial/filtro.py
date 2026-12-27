"""El filtro de la parte 4: retiene lo que está por salir si tiene la marca escrita tal cual."""
import administracion


def tiene_la_marca(contenido):
    return administracion.marca() in contenido
