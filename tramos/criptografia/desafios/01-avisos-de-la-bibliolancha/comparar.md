Podés leer una parte y corregir antes de pasar a la siguiente. El programa está en la parte 2 y los casos, en la 3, al revés que en la consigna: tus casos se prueban con un programa que cumple. Si usás un asistente, también sirve para revisar lo que te conteste.

<!-- con-niveles
**Si hiciste la versión esencial,** la parte 4 no cuenta.
-->

Si no podés correr Python, seguí en papel cada caso y cada versión.

## 1. Los cinco pedidos

| Pedido | Contra quién | Clave o referencia | Herramienta | Qué queda sin cubrir, por ejemplo |
| --- | --- | --- | --- | --- |
| A. Los avisos | Quien maneja el repetidor | La misma clave en la oficina y en las pantallas | **MAC** | Que se repita un aviso verdadero, si nadie mira el número |
| B. Los préstamos | Quien entra al disco alquilado | Una clave, solo en la oficina | **Cifrado autenticado** | Que repongan una lista vieja, que también abre |
| C. El mapa del río | Quien escribe en la carpeta, y la bajada que se corta | Sin clave. Los 64 caracteres, dictados por teléfono | **Hash** | Que el mapa publicado tenga un error |
| D. Las constancias | Cualquiera que quiera fabricar una | La privada, solo en la oficina. La pública, a la vista | **Firma** | Que roben la clave privada |
| E. El nivel del río | El error o el engaño del capitán | No corresponde | **Ninguna** | Todo: ninguna mira el río. Hace falta otra medición |

**Lo que separa A de D.** En A comprueban las pantallas, y no se desconfía de ellas. En D comprueba cualquiera: con un MAC, quien comprueba también podría fabricar.

**Lo que hace servir a C.** La huella llega por teléfono. Si estuviera en la misma carpeta, quien cambia el mapa cambia también la huella.

Una firma en A también cumple. Pide un par de claves y agrega algo que nadie pidió: que una pantalla no pueda fabricar avisos. Un MAC en C también cumple, si dijiste quién tiene la clave.

**El objetivo 1 queda en «logrado»** si coinciden las cinco herramientas, o si justificaste otra que cumple. En cada una tienen que estar contra quién protege, quién tiene la clave o dónde queda la referencia, y algo cierto que queda sin cubrir.

## 2. Tu programa

Este cumple las cinco reglas. Es `muelle.py` desde `def marcar`:

```python
def marcar(cuerpo, clave):
    return hmac.new(clave, cuerpo, hashlib.sha256).hexdigest()


def decidir(cuerpo, marca, clave, muelle, estado, ahora):
    if not hmac.compare_digest(marcar(cuerpo, clave), marca):
        return "marca"
    aviso = json.loads(cuerpo)
    if aviso["muelle"] != muelle:
        return "muelle"
    if ahora > aviso["hasta"]:
        return "vencido"
    if aviso["numero"] <= estado["ultimo"]:
        return "viejo"
    estado["ultimo"] = aviso["numero"]
    return "muestra"
```

**Las fallas del programa recibido son tres:**

| Falla | Qué permite |
| --- | --- |
| La marca cubre solo el texto | Tomar un aviso de ayer, ponerle otro número y otra hora, y que se muestre hoy |
| Mira y anota el número antes de comprobar la marca | Mandar un aviso falso con el número 9999. Se rechaza, pero desde ahí todos los verdaderos son «viejos» |
| Acepta el mismo número | Que se muestre dos veces el mismo aviso |

Los casos para probarlo están en la parte 3. Pegalos en tu `casos.py`, sumá este al final y correlo con tu programa:

```python
caso("no es JSON", b"hola", MARCA_BUENA, 40, 202705141030, "marca", 40)
```

La regla 1 mira los bytes tal como llegaron, así que la marca se comprueba antes de leer el JSON.

**El objetivo 3 queda en «logrado»** si coinciden todos y la marca sale de la biblioteca. Comparar las marcas con `==` también vale: `compare_digest`, además, no da pistas con el tiempo que tarda.

## 3. Tus casos

Estos doce, más el que ya venía, descubren todo lo de abajo. No hace falta que los tuyos sean iguales.

```python
MARCA_BUENA = marcar(BUENO, CLAVE)
caso("texto cambiado", aviso(texto="Pasa a las 9"), MARCA_BUENA, 40, 202705141030, "marca", 40)
caso("número cambiado", aviso(numero=42), MARCA_BUENA, 40, 202705141030, "marca", 40)
caso("otros espacios", BUENO.replace(b": ", b":"), MARCA_BUENA, 40, 202705141030, "marca", 40)
caso("otra clave", BUENO, marcar(BUENO, OTRA), 40, 202705141030, "marca", 40)
caso("falso y viejo", aviso(numero=39), MARCA_BUENA, 40, 202705141030, "marca", 40)
JUNCO = aviso(muelle="junco", numero=900)
caso("otro muelle", JUNCO, marcar(JUNCO, CLAVE), 40, 202705141030, "muelle", 40)
caso("minuto justo", BUENO, MARCA_BUENA, 40, 202705141200, "muestra", 41)
TARDE = aviso(numero=900)
caso("un minuto tarde", TARDE, marcar(TARDE, CLAVE), 40, 202705141201, "vencido", 40)
caso("el mismo otra vez", BUENO, MARCA_BUENA, 41, 202705141030, "viejo", 41)
caso("atrasado", BUENO, MARCA_BUENA, 45, 202705141030, "viejo", 45)
caso("vencido y viejo", BUENO, MARCA_BUENA, 41, 202705141201, "vencido", 41)
caso("rompe tres reglas", JUNCO, marcar(JUNCO, CLAVE), 900, 202705141201, "muelle", 900)
```

**Primero corré los tuyos con el programa de la parte 2.** Si uno no coincide, lo esperado está mal: volvé a las reglas.

**Después hacé estos cambios de a uno** en ese programa. Con cada uno, por lo menos un caso tuyo tiene que dar `NO COINCIDE`. Volvé al programa correcto antes del siguiente.

| Versión | Cambio | Regla | Un caso que la descubre |
| --- | --- | --- | --- |
| 1 | En `marcar`, en lugar de `cuerpo`: `json.loads(cuerpo)["texto"].encode()` | 1 | Número cambiado |
| 2 | En `marcar`: `return hashlib.sha256(cuerpo).hexdigest()` | 1 | Otra clave |
| 3 | En `marcar`, en lugar de `cuerpo`: `json.dumps(json.loads(cuerpo)).encode()` | 1 | Otros espacios |
| 4 | Sacar las dos líneas que miran el muelle | 2 | Otro muelle |
| 5 | Sacar las dos líneas que miran `hasta` | 3 | Un minuto tarde |
| 6 | `ahora >= aviso["hasta"]` | 3 | Minuto justo |
| 7 | `aviso["numero"] < estado["ultimo"]` | 4 | El mismo otra vez |
| 8 | Subir al comienzo `aviso = json.loads(cuerpo)` y las tres líneas del número | 5 | Falso y viejo |
| 9 | Mirar y anotar el número entre la marca y el muelle | 5 | Otro muelle |
| 10 | Sacar `estado["ultimo"] = aviso["numero"]` | 5 | Intacto |

La versión 2 merece una pausa. Un hash sin clave cubre todos los bytes y rechaza cualquier aviso cambiado con la marca vieja. Falla cuando quien cambia el aviso rehace la marca, y para eso no necesita nada.

**El objetivo 2 queda en «logrado»** cuando tus casos coinciden con el programa correcto y descubren las diez.

## 4. La clave

**Cuántas.** 31 días × 24 horas × 60 minutos = 44.640. SHA-256 siempre da 256 bits, pero acá solo puede dar uno de 44.640 resultados. Es algo más de 15 bits.

**Cuál.** La del `2027-05-19 16:42`, que empieza con `23bfd6c2`. Un programa que la encuentra, con el `muelle.py` recibido:

```python
import datetime

from clave_vieja import CUERPO, MARCA, clave_de
from muelle import marcar

momento = datetime.datetime(2027, 5, 1)
while momento.month == 5:
    clave = clave_de(momento.strftime("%Y-%m-%d %H:%M"))
    if marcar(CUERPO, clave) == MARCA:
        print(momento, clave.hex()[:8])
    momento += datetime.timedelta(minutes=1)
```

Tarda unos segundos como mucho. Con tu `marcar` corregido no aparece nada: el aviso se marcó con el otro.

**Una clave bien hecha:** `secrets.token_bytes(32)`. También sirve `os.urandom(32)`.

**Que la búsqueda no la encuentre** muestra que no es una de las 44.640. No muestra que nadie pueda conocerla: podría estar a la vista en otro lado. Lo que la hace difícil de adivinar es cómo se generó.

**Qué hacer.** Poner una clave nueva en la oficina y en cada pantalla, por un camino que no sea la radio, y dejar de usar la vieja. Los avisos recibidos hasta hoy no se pueden dar por buenos solo por su marca: quien maneja el repetidor pudo hacer la misma búsqueda y marcar los suyos. Además, la marca cubría solo el texto.

**El objetivo 4 queda en «logrado»** si tenés la cuenta, que los 256 bits no ayudan, el minuto con sus 8 caracteres, una clave de 16 bytes o más pedida al azar del sistema y esas tres conclusiones: qué muestra la búsqueda, qué se hace con la clave y qué pasa con los avisos de antes. Si no pudiste correr Python, alcanza con el programa escrito.

## 5. Cómo seguir

- **<!-- con-niveles Los objetivos de tu versión--><!-- sin-niveles -->Los cuatro objetivos<!-- /sin-niveles --> en «logrado»:** el desafío está cumplido.<!-- con-niveles  Son los cuatro en la completa, y el 1, el 2 y el 3 en la esencial.--> Guardá tu trabajo.
- **Alguno en «todavía no»:** corregí y repetí la parte que corresponde. Si necesitaste copiar la solución, cerrala y escribila de nuevo otro día, sin mirar.
- **Si un asistente te dijo otra cosa,** escribí su aviso como un `caso` y correlo con los dos programas. Vale lo que dicen las cinco reglas.

> **Fuente:** el caso, los programas, las versiones y los casos son propios. Los resultados salen de correrlos con Python 3.14.
