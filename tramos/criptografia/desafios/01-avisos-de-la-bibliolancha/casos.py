# Tus casos. Prueba el programa que está en muelle.py, en esta misma carpeta.
import json

from muelle import decidir, marcar

CLAVE = bytes(range(32))  # de prueba: no protege nada
OTRA = bytes(32)          # la de alguien de afuera


def aviso(**cambios):
    """Los bytes de un aviso para la pantalla del Ceibo. aviso(numero=42) cambia solo el número."""
    datos = {"muelle": "ceibo", "numero": 41, "hasta": 202705141200, "texto": "Pasa a las 11"}
    datos.update(cambios)
    return json.dumps(datos, ensure_ascii=False).encode()


def caso(nombre, cuerpo, marca, ultimo, ahora, esperado, ultimo_despues):
    """Corre un caso en la pantalla del Ceibo. ultimo es el número del último aviso que mostró."""
    estado = {"ultimo": ultimo}
    try:
        dio = decidir(cuerpo, marca, CLAVE, "ceibo", estado, ahora)
    except Exception as error:
        dio = type(error).__name__
    bien = (dio, estado["ultimo"]) == (esperado, ultimo_despues)
    print("coincide   " if bien else "NO COINCIDE", nombre, "| dio:", dio, estado["ultimo"])


BUENO = aviso()
caso("intacto", BUENO, marcar(BUENO, CLAVE), 40, 202705141030, "muestra", 41)
# Escribí los tuyos abajo, con la misma forma.
