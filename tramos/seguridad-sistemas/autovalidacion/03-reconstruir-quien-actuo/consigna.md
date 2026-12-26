# Desafío 3 · Reconstruir quién actuó y decidir qué acceso retirar

Cubre las clases 11 a 14 y se resuelve con lo visto hasta la 14.

**Si hiciste solo las clases esenciales, hay una versión más corta.** Kerberos usa la clase 12, para profundizar: podés saltear las frases 8 y 9 de la parte 2 y las entradas c, d, e y f de la 3. Hacé todo lo demás. Validá con «esencial».

En una liga de ajedrez cambió el resultado de una partida, y el mismo día alguien dejó de trabajar ahí. Reconstruís qué pasó, decidís qué está probado, encontrás qué accesos quedaron abiertos y corregís el programa que acepta los permisos de un agente. Validás tu trabajo con un agente o con la solución para comparar. No hace falta esperar a nadie.

- **Ayuda permitida: documentación.** Valen las lecturas de las clases 11 a 14 y las páginas que enlazan. El asistente entra recién para validar.
- **Dónde se hace.** Las partes 1 a 3, en papel o en un archivo de texto. La 4 usa Python 3.9 o posterior, sin instalar nada más. Si no lo tenés, podés escribir la función y seguir los casos a mano.
- **Cuánto lleva.** Alrededor de tres horas. Es una estimación: todavía no la medimos. Podés cortar al terminar cualquier parte y no hay límite de intentos.
- **No bloquea nada.** Podés seguir con la clase siguiente o con el proyecto aunque no lo hayas terminado.

## El caso

Caso ficticio. Una liga de ajedrez por correspondencia guarda los resultados en el equipo `torre`, con Debian 13. Hoy es miércoles 10 de marzo de 2027 y son las 14:30. Todas las horas están en UTC y los relojes coinciden.

| Quién | Qué hace |
| --- | --- |
| Ismael, cuenta `ismael` | Árbitro. Es la única persona que carga resultados |
| Berta, cuenta `berta` | Tesorera |
| Gaspar, cuenta `gaspar` | Armaba el fixture, el calendario de partidas. Hoy a las 14:00 dejó la liga |
| `agente-fixture` | Un agente que trabaja con permisos prestados |
| `agente-avisos` | Otro agente |
| `posiciones` | Un servicio de `torre`. Lee los resultados y arma la tabla |

**El archivo.** `/srv/liga/resultados.csv` es de root, y las demás cuentas solo lo leen. Cada renglón es una partida y quién ganó. Si una partida figura dos veces, vale la última. Ismael agrega renglones con esta regla de sudo, que pide su propia contraseña:

```text
ismael ALL=(root) /usr/bin/tee -a /srv/liga/resultados.csv
```

**Los registros.** Los de `torre`, el KDC y la puerta están **completos desde las 8:00**. Se copian al momento a otro equipo donde no entra ninguna de estas cuentas, y nadie los cambió. Una regla de auditoría vigila `resultados.csv` desde antes de las 8:00 y anota cada vez que se abre para escribir. Los renglones están recortados.

### `torre`, auditoría

```text
A1  09:02:11  LOGIN      auid=gaspar ses=21
A2  09:48:05  LOGIN      auid=ismael ses=23
A3  09:51:40  SYSCALL    openat O_WRONLY|O_APPEND  auid=ismael uid=root ses=23 comm=tee
A4  11:10:26  USER_END   auid=ismael ses=23   (se cerró la sesión)
A5  11:42:50  LOGIN      auid=berta ses=24
A6  12:17:30  USER_AUTH  auid=gaspar uid=gaspar ses=21 acct=ismael exe=/usr/bin/su res=success
A7  12:18:43  USER_CMD   auid=gaspar uid=ismael ses=21 cmd=tee -a /srv/liga/resultados.csv exe=/usr/bin/sudo res=success
A8  12:18:44  SYSCALL    openat O_WRONLY|O_APPEND  auid=gaspar uid=root ses=21 comm=tee
A9  12:19:30  USER_END   auid=gaspar ses=21 acct=ismael exe=/usr/bin/su   (se cerró la shell de su)
A10 12:30:00  SYSCALL    openat O_RDWR  auid=unset uid=root ses=unset ppid=1 comm=posiciones
```

`su ismael` abre una shell como `ismael` y pide **la contraseña de `ismael`**. Las sesiones 21 y 24 siguen abiertas.

### `torre`, journal

```text
J1  12:18:43  SYSLOG_IDENTIFIER=sudo        _COMM=sudo    _UID=ismael  _AUDIT_LOGINUID=gaspar  _AUDIT_SESSION=21
              MESSAGE=ismael : COMMAND=/usr/bin/tee -a /srv/liga/resultados.csv
J2  12:33:09  SYSLOG_IDENTIFIER=posiciones  _COMM=logger  _UID=berta   _AUDIT_LOGINUID=berta   _AUDIT_SESSION=24
              MESSAGE=partida 118 corregida por ismael
```

### El archivo

Hay una copia automática cada hora en punto. Nadie alteró a mano la fecha del archivo. Entre una copia y otra, esto es todo lo que cambió:

```text
F1  de las 09:00 a las 10:00   se agregó  118;blancas
F2  de las 12:00 a las 13:00   se agregó  118;negras
F3  a las 14:30, stat dice     Modify: 2027-03-10 12:18:44
```

### El KDC

```text
K1  09:04:00  gaspar  ticket inicial, vence 19:04:00, no se renueva
K2  09:10:22  gaspar  ticket para pagos, vence 19:04:00
K3  14:06:40  gaspar  pide un ticket inicial: CLIENT LOCKED OUT
K4  14:12:05  gaspar  ticket para actas, vence 19:04:00
```

### La puerta del fixture

Es el programa que decide cada pedido de los agentes. A las 13:40 Gaspar le prestó a `agente-fixture` el permiso `t-61`: `sub` es `gaspar`, `act` es `agente-fixture`, sirve para leer y escribir el fixture, y vence a las 14:55.

```text
P1  13:55  pidió gaspar  hizo agente-fixture  escribir abril.csv  t-61  cumplido
P2  14:20  pidió gaspar  hizo agente-fixture  escribir abril.csv  t-61  cumplido
P3  14:25  llama agente-avisos                leer abril.csv      t-61  rechazado: actor
```

### La baja y lo que quedó

A las 14:00 se hicieron dos cosas, y nada más:

```text
torre   usermod -L -e 1 gaspar
KDC     kadmin.local modify_principal -allow_tix gaspar
```

Esto es lo que se sabe de cada lugar donde Gaspar trabajaba:

- **`torre`** acepta por SSH clave o contraseña. Gaspar entraba con su clave.
- **`pagos` y `actas`** comprueban el ticket en cada pedido, y después una lista propia de personas. Gaspar está en las dos listas.
- **`sala`**, el programa de mensajes, comprueba el ticket solo al conectarse. Gaspar está conectado desde las 10:20. No tiene lista de personas. Quien administra puede hacer dos cosas, por separado: bloquear a una persona, que frena sus conexiones nuevas, y cerrar una conexión abierta.
- **`tablas`** es una aplicación web. Gaspar entró a las 9:30 con la cuenta de la liga, y la aplicación abrió su propia sesión, que dura 12 horas desde el ingreso. No vuelve a preguntarle a nadie, y quien administra puede cerrarla. La página de ingreso de la liga comprueba la contraseña con el KDC cada vez.
- **La puerta** tiene una lista de permisos retirados. Hoy está vacía.

## Qué hay que hacer

### 1. Qué pasó con la partida 118

Escribí un párrafo que lo cuente en orden, con los renglones que lo muestran. Tiene que decir desde qué sesión se hizo cada cambio, con qué cuenta y cómo se llegó a esa cuenta. Cerralo con algo importante que estos registros no dicen.

### 2. Diez afirmaciones

Para cada una: **probada**, si un renglón la muestra; **refutada**, si un renglón la contradice; o **no alcanza**, si no se puede decidir con lo que hay. Nombrá el renglón que la decide. En «no alcanza», qué dato haría falta.

1. `118;negras` se agregó desde una sesión que había empezado con la cuenta `gaspar`.
2. El cambio de las 12:18 lo hizo un proceso que no venía de ninguna sesión.
3. Gaspar, la persona, escribió `118;negras`.
4. Desde la sesión 21 se usó la contraseña correcta de `ismael`.
5. `118;negras` se cargó desde la sesión que Ismael abrió a las 9:48.
6. El renglón J2 lo mandó el servicio `posiciones`.
7. El renglón J2 se mandó para tapar el cambio.
8. Después de la baja, el KDC entregó un ticket a nombre de `gaspar`.
9. Con el ticket de K4 se leyó un acta.
10. A las 12:30, `posiciones` cambió el contenido de `resultados.csv`.

### 3. Qué acceso retirar

**a.** Son las 14:30 y nadie hace nada más. Para cada camino: ¿todavía sirve?, ¿hasta cuándo?, ¿por qué la baja lo cortó o no?

| | Camino |
| --- | --- |
| a | Entrar a `torre` por SSH con la clave de Gaspar |
| b | La sesión 21, que ya está abierta |
| c | Pedir un ticket inicial con la contraseña de Gaspar |
| d | `pagos`, con el ticket de K2 |
| e | `actas`, con el ticket de K4 |
| f | `sala` |
| g | El permiso `t-61`, por medio de `agente-fixture` |
| h | `tablas` |
| i | Entrar a `torre` por SSH como `ismael`, con su contraseña |

**b.** Para cada camino que sirve: cómo lo cortás ahora y a quién más afecta. Elegí, si podés, uno que no afecte a nadie más.

**c.** En qué orden lo hacés, qué guardás antes y qué hacés con las cuentas de Ismael y de Berta.

**d.** Por lo menos seis pruebas para después, con lo que esperás ver: tres que tienen que fallar y tres que tienen que seguir andando.

### 4. La puerta

La firma del permiso la comprueba otra pieza, antes. La función `decidir` mira el resto y contesta `True` o `False`. Este es el programa de hoy, `puerta.py`, con sus cinco casos. Las horas van en minutos desde las 0:00: 870 son las 14:30 y 895, las 14:55.

```python
EMISOR = "https://entrada.example/liga"

def decidir(cabecera, campos, llama, permiso, ahora, retirados):
    if cabecera.get("typ") == "JWT":
        return False
    if not campos["iss"].startswith(EMISOR):
        return False
    if "fixture" not in campos["aud"]:
        return False
    if ahora > campos["exp"]:
        return False
    if campos.get("act") and campos["act"]["sub"] != llama:
        return False
    if permiso not in campos["scope"]:
        return False
    if retirados and campos["jti"] in retirados:
        return False
    return True

FALTA = object()

def caso(nombre, esperado, tipo="at+jwt", llama="agente-fixture",
         permiso="fixture:leer", ahora=870, retirados=(), **cambios):
    campos = {"iss": EMISOR, "sub": "gaspar", "act": {"sub": "agente-fixture"},
              "aud": "fixture", "scope": "fixture:leer fixture:escribir",
              "exp": 895, "jti": "t-61"}
    campos.update(cambios)
    campos = {k: v for k, v in campos.items() if v is not FALTA}
    cabecera = {} if tipo is FALTA else {"typ": tipo}
    try:
        dio = decidir(cabecera, campos, llama, permiso, ahora, retirados)
    except Exception as error:
        dio = "se cortó: " + type(error).__name__
    print("bien   " if dio is esperado else "REVISAR", nombre, "->", dio)

caso("el permiso de las 14:30", True)
caso("un token de identidad", False, tipo="JWT")
caso("otro emisor", False, iss="https://entrada.example/club")
caso("vencido hace rato", False, ahora=960)
caso("retirado", False, retirados=["t-61"])
```

Los cinco salen `bien`, y aun así el programa acepta permisos que no debería. Un caso nuevo se agrega en un renglón. Con `FALTA` se saca un campo: `caso("sin emisor", False, iss=FALTA)`.

**Lo que tiene que hacer `decidir`.** Contesta `True` solo si se cumple todo:

1. `typ` es `at+jwt` o `application/at+jwt`, con mayúsculas o minúsculas.
2. `iss` es exactamente `EMISOR`.
3. `aud` es el texto `fixture`, o una lista que lo contiene.
4. `exp` está y no llegó. A la hora exacta de `exp`, ya no vale.
5. Quien llama es quien puede usarlo: si hay `act`, el `sub` de adentro; si no hay, el `sub` del permiso.
6. El permiso pedido está, entero, en `scope`, que es un texto con los permisos separados por espacios.
7. `jti` está y no figura en `retirados`. Si `retirados` es `None`, la lista no se pudo leer: rechaza.

Si falta un campo que necesita, rechaza y no se corta. Los campos que están traen el tipo de dato esperado: no hace falta comprobarlo.

- **a.** Escribí `decidir` corregida.
- **b.** Agregá por lo menos ocho casos: seis que el programa de hoy decide mal o donde se corta, cada uno por una razón distinta, y dos que tienen que dar `True`. Corré los trece y pegá la salida. Si los seguiste a mano, decilo.
- **c.** ¿Qué cambia en la puerta retirar `t-61` a las 14:31? ¿Qué pasa con lo que `agente-fixture` ya escribió?

## Qué tenés que lograr

1. **Reconstruís el cambio** sin confundir la cuenta, la sesión y la persona.
2. **Separás lo probado** de lo refutado y de lo que no alcanza, con el renglón que lo decide.
3. **Retirás lo que quedó abierto,** en un orden que sirve y sin cortar a quien sigue trabajando.
4. **La puerta cumple las siete reglas** y tus casos lo muestran.

## Qué entregás

Un solo texto con las cuatro partes numeradas, con la función y la salida de los casos.

## Validá tu trabajo

### Con un agente

1. Abrí [`validador.md`](validador.md) y copiá el texto entero. En GitHub, usá el botón *Copy raw file*. **Hacelo cuando tengas tu trabajo terminado:** adentro están los resultados.
2. Pegalo en el asistente que uses. Completá al comienzo la línea «Versión que hice». Sirve uno gratuito. Cuando te pida el trabajo, pegá tus cuatro partes, sin datos personales.
3. Por cada objetivo contesta **«logrado»** o **«todavía no»** (o **«no corresponde»**, si hiciste la esencial), con un dato concreto de tu trabajo. Si falta algo, te nombra todo lo que falta y te da una pista, no la solución. Corregí y volvé a pegar tu trabajo entero.

**El agente puede equivocarse**, también cuando suena seguro: puede acusar a alguien sin prueba, inventar una regla o decir que corrió un programa que no corrió. No le creas sin mirar:

- **Si dice que algo está probado,** pedile el renglón y leé si dice eso o si lo está suponiendo.
- **Si dice que un acceso ya no sirve,** preguntale quién decide en ese momento y si mira el dato que cambió.
- **Si dice que tu función falla,** pedile el caso exacto, agregalo con `caso(…)` y correlo vos.
- **Si dice «logrado» en la parte 4,** cambiá una regla de tu función a propósito y mirá si tus casos lo notan.
- Si no coincide con lo que dijo, vale lo que comprobaste. Mostráselo y pedile que revise.
- Si inventa reglas, te da la solución o sigue confundido, empezá un chat nuevo o validate sin agente.

### Sin un agente

Usá [`comparar.md`](comparar.md). Trae las respuestas, una función que cumple, 26 casos para correr con la tuya y cómo decidir si lo tuyo también sirve. Alcanza para cerrar el desafío. Abrilo cuando tengas tu trabajo terminado.

## Cuándo está cumplido

Lo decidís vos. Está cumplido cuando **los cuatro objetivos quedan en «logrado»** y tenés, para cada uno, el dato concreto que lo muestra y que comprobaste. No se promedia: si uno queda en «todavía no», corregí y volvé a validar. En la versión esencial, lo que quedó como «no corresponde» no cuenta.

## Si te trabás

- **No sabés de quién es un renglón con `uid=root`.** Mirá con qué cuenta empezó la sesión. Volvé a la [lectura 1 de la clase 11](../../clases/11-quien-hizo-que/lectura-1.md).
- **Un renglón dice ser de un servicio.** Mirá quién eligió ese nombre. Volvé a la [lectura 2 de la clase 11](../../clases/11-quien-hizo-que/lectura-2.md).
- **No sabés si la baja cortó algo.** Hacé las dos preguntas de la [lectura 3 de la clase 12](../../clases/12-directorio-y-kerberos/lectura-3.md).
- **No entendés qué comprueba un campo.** Volvé a la [lectura 2 de la clase 13](../../clases/13-entrar-con-otra-cuenta/lectura-2.md).
- **No sabés quién puede usar el permiso.** Volvé a la [lectura 2 de la clase 14](../../clases/14-servicio-y-agente/lectura-2.md).
- **Python marca un error al empezar.** Leé la última línea: dice qué y en qué renglón. Suele ser un paréntesis o la sangría.
- **Pasaron veinte minutos y no avanzás.** Dejalo y volvé otro día, o abrí `comparar.md` y leé solo la parte en la que te trabaste.

> **Fuente:** el caso, los registros y el programa son propios; los registros imitan el formato de los de verdad y están recortados. `act` y el permiso prestado, del [RFC 8693](https://www.rfc-editor.org/rfc/rfc8693.html), §4.1, y el tipo `at+jwt`, del [RFC 9068](https://www.rfc-editor.org/rfc/rfc9068.html), §2.1; en inglés, y solo se enlazan. Que un modelo puede presentar con seguridad algo falso está en [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), sección 2.2, en inglés.
