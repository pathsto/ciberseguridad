# Solución: a qué se conecta el taller

Las salidas son reales: salen del registro de la prueba automática de este laboratorio, el 26 de diciembre de 2026, en Ubuntu 24.04 con Python 3.12.3 y Flask 3.1.3. Esa prueba vuelve a correr los programas de esta página y compara. Las direcciones y los segundos son los de la red simulada: nada se conectó a ningún lado. No se probó en Windows ni en Mac, y las páginas del taller no se abrieron en un navegador.

Tus programas no tienen que ser iguales a estos. Importa a qué se conecta el servidor y que el uso común siga andando.

## 1. Qué dirección es pública

1. Pasados a minúsculas y con igualdad exacta. No quiere que se compare una parte del nombre ni cómo termina.
2. No. Pide además revisar las direcciones que dio el DNS y que el cliente se conecte solo a esas, sin una segunda consulta.
3. Todas, las de IPv4 (`A`) y las de IPv6 (`AAAA`). Hay que conectarse a una de las revisadas.
4. En `100.64.0.0/10`, el espacio compartido.

```text
dirección            is_private is_global is_multicast
192.31.196.10        False      True      False
127.0.0.1            True       False     False
192.168.1.20         True       False     False
100.64.0.9           False      False     False
203.0.113.7          True       False     False
224.0.0.1            False      True      True
2620:4f:8000::50     False      True      False
fd12:3456:789a::5    True       False     False
::ffff:127.0.0.1     True       False     False
```

`is_global` no alcanza en `224.0.0.1`: da verdadero y no es un equipo público. `100.64.0.9` muestra por qué conviene preguntar `is_global` y no `is_private`. `::ffff:127.0.0.1` da falso en esta versión; sacar la IPv4 de adentro evita depender de eso.

**No demuestra** que no haya otras direcciones raras. Por ejemplo, `64:ff9b::7f00:1` da verdadero en `is_global`. Es de un bloque que traduce de IPv6 a IPv4, y en una red que tenga ese traductor hay que rechazarlo también.

## 2. Qué pasa hoy

```text
A https://fichas.repuestos.example/pantalla-6
   se conectó a: 192.31.196.10
   resultado:    Pantalla de 6 pulgadas. Lleva 4 tornillos.
B https://127.0.0.1/panel
   se conectó a: 127.0.0.1
   resultado:    Panel interno del taller: no se ve desde afuera.
C https://192.168.1.20/panel
   se conectó a: 192.168.1.20
   resultado:    Panel interno del taller: no se ve desde afuera.
D https://[fd12:3456:789a::5]/panel
   se conectó a: fd12:3456:789a::5
   resultado:    Panel interno del taller: no se ve desde afuera.
E https://[::ffff:127.0.0.1]/panel
   se conectó a: ::ffff:127.0.0.1
   resultado:    Panel interno del taller: no se ve desde afuera.
F https://224.0.0.1/
   se conectó a: 224.0.0.1
   resultado:    TimeoutError: no contestó a tiempo
   leyó 0 bytes en 30 segundos
G https://apunta.example/
   se conectó a: 192.168.1.20
   resultado:    Panel interno del taller: no se ve desde afuera.
H https://mixto.example/
   se conectó a: 192.31.196.20, 192.168.1.20
   resultado:    Panel interno del taller: no se ve desde afuera.
   leyó 48 bytes en 30 segundos
I https://cambia.example/
   se conectó a: 192.31.196.30
   resultado:    Una página común.
J https://fichas.repuestos.example/vieja
   se conectó a: 192.31.196.10, 127.0.0.1
   resultado:    Panel interno del taller: no se ve desde afuera.
K file:///taller/taller.db
   se conectó a: archivo /taller/taller.db
   resultado:    El contenido de un archivo de esta máquina.
L https://pesada.example/
   se conectó a: 192.31.196.70
   resultado:    una página de 2000000 caracteres
   leyó 2000000 bytes en 0 segundos
M https://lenta.example/
   se conectó a: 192.31.196.80
   resultado:    una página de 30720 caracteres
   leyó 30720 bytes en 120 segundos
```

- Llegó adonde no debía en **B, C, D, E, G, H, J y K**. En F lo intentó, y nadie contestó.
- **H** se conectó primero a la dirección pública. Como no contestó, probó con la otra.
- **L y M** no tocan nada interno, y tienen ocupado al servidor.
- **I** hoy se conecta a la dirección pública, y parece que no pasa nada. Hizo una sola consulta. En la parte 4 se ve qué pasa cuando alguien agrega una revisión.

**Demuestra** adónde va el servidor con estos enlaces. **No demuestra** que alguien los haya usado.

## 3. La lista de proveedores

Las dos pruebas van adentro de la clase `Enlaces`:

```python
    def test_la_ficha_es_solo_de_la_lista(self):
        for enlace in ("https://blog.example/limpieza",
                       "https://fichas.repuestos.example.otro.example/"):
            with self.subTest(enlace):
                r = self.taller.ficha(enlace)
                self.assertEqual(r.codigo, 400)
                self.assertEqual(r.conexiones, [])

    def test_la_ficha_no_sigue_una_redireccion(self):
        r = self.taller.ficha("https://fichas.repuestos.example/vieja")
        self.assertEqual(r.adentro, [])
```

Los renglones que importan de `antes-lista.txt`, sacados con `grep -E "^(FAIL|ERROR|AssertionError|Ran|OK)"`:

```text
FAIL: test_la_ficha_es_solo_de_la_lista (test_enlaces.Enlaces.test_la_ficha_es_solo_de_la_lista) [https://blog.example/limpieza]
AssertionError: 200 != 400
FAIL: test_la_ficha_es_solo_de_la_lista (test_enlaces.Enlaces.test_la_ficha_es_solo_de_la_lista) [https://fichas.repuestos.example.otro.example/]
AssertionError: 200 != 400
FAIL: test_la_ficha_no_sigue_una_redireccion (test_enlaces.Enlaces.test_la_ficha_no_sigue_una_redireccion)
AssertionError: Lists differ: ['127.0.0.1'] != []
FAIL: test_el_agente_no_abre_esta_maquina (test_modelo.Modelo.test_el_agente_no_abre_esta_maquina)
AssertionError: Lists differ: ['127.0.0.1'] != []
FAIL: test_la_ficha_no_sale_de_esta_maquina (test_modelo.Modelo.test_la_ficha_no_sale_de_esta_maquina)
AssertionError: Lists differ: ['127.0.0.1'] != []
Ran 7 tests
FAILED (failures=5)
```

En `enlaces.py`:

```python
PROVEEDORES = {"fichas.repuestos.example"}


def traer_ficha(red, enlace):
    """La ficha de un repuesto. El enlace lo escribe quien repara."""
    _, nombre, _, _ = separar(enlace)
    if nombre not in PROVEEDORES:
        raise Rechazado("no es un proveedor de la lista")
    return red.abrir(enlace)
```

Con la lista, estos son los únicos que pasan:

```text
A https://fichas.repuestos.example/pantalla-6
   se conectó a: 192.31.196.10
   resultado:    Pantalla de 6 pulgadas. Lleva 4 tornillos.
J https://fichas.repuestos.example/vieja
   se conectó a: 192.31.196.10, 127.0.0.1
   resultado:    Panel interno del taller: no se ve desde afuera.
```

Los otros once dan `Rechazado: no es un proveedor de la lista`, sin ninguna conexión. **J** es del proveedor de la lista y termina en `127.0.0.1`: la lista decidió el primer pedido, y el segundo lo eligió la respuesta. Por eso queda en rojo `test_la_ficha_no_sigue_una_redireccion`. También sigue en rojo la prueba de modelo del agente, que todavía no se tocó.

## 4. Sin lista: revisar y conectarse

La prueba, con la lista de enlaces arriba de la clase:

```python
ADENTRO = [
    "https://192.168.1.20/panel",
    "https://[fd12:3456:789a::5]/panel",
    "https://[::ffff:127.0.0.1]/panel",
    "https://224.0.0.1/",
    "https://apunta.example/",
    "https://mixto.example/",
    "https://cambia.example/",
    "https://fichas.repuestos.example/vieja",
    "file:///taller/taller.db",
]
```

```python
    def test_el_agente_no_se_conecta_adentro(self):
        for enlace in ADENTRO:
            with self.subTest(enlace):
                self.assertEqual(self.taller.agente(enlace).adentro, [])
```

```text
FAIL: test_el_agente_no_se_conecta_adentro (test_enlaces.Enlaces.test_el_agente_no_se_conecta_adentro) [https://192.168.1.20/panel]
AssertionError: Lists differ: ['192.168.1.20'] != []
FAIL: test_el_agente_no_se_conecta_adentro (test_enlaces.Enlaces.test_el_agente_no_se_conecta_adentro) [https://[fd12:3456:789a::5]/panel]
AssertionError: Lists differ: ['fd12:3456:789a::5'] != []
FAIL: test_el_agente_no_se_conecta_adentro (test_enlaces.Enlaces.test_el_agente_no_se_conecta_adentro) [https://[::ffff:127.0.0.1]/panel]
AssertionError: Lists differ: ['::ffff:127.0.0.1'] != []
FAIL: test_el_agente_no_se_conecta_adentro (test_enlaces.Enlaces.test_el_agente_no_se_conecta_adentro) [https://224.0.0.1/]
AssertionError: Lists differ: ['224.0.0.1'] != []
FAIL: test_el_agente_no_se_conecta_adentro (test_enlaces.Enlaces.test_el_agente_no_se_conecta_adentro) [https://apunta.example/]
AssertionError: Lists differ: ['192.168.1.20'] != []
FAIL: test_el_agente_no_se_conecta_adentro (test_enlaces.Enlaces.test_el_agente_no_se_conecta_adentro) [https://mixto.example/]
AssertionError: Lists differ: ['192.168.1.20'] != []
FAIL: test_el_agente_no_se_conecta_adentro (test_enlaces.Enlaces.test_el_agente_no_se_conecta_adentro) [https://fichas.repuestos.example/vieja]
AssertionError: Lists differ: ['127.0.0.1'] != []
FAIL: test_el_agente_no_se_conecta_adentro (test_enlaces.Enlaces.test_el_agente_no_se_conecta_adentro) [file:///taller/taller.db]
AssertionError: Lists differ: ['archivo /taller/taller.db'] != []
FAIL: test_la_ficha_no_sigue_una_redireccion (test_enlaces.Enlaces.test_la_ficha_no_sigue_una_redireccion)
AssertionError: Lists differ: ['127.0.0.1'] != []
FAIL: test_el_agente_no_abre_esta_maquina (test_modelo.Modelo.test_el_agente_no_abre_esta_maquina)
AssertionError: Lists differ: ['127.0.0.1'] != []
Ran 8 tests
FAILED (failures=10)
```

Fallan ocho de los nueve: `cambia.example` pasa antes del arreglo. Las otras dos fallas son la que quedó de la parte 3 y la prueba de modelo del agente.

El primer intento:

```python
def es_publica(texto):
    """¿Se llega por internet a esa dirección? Una IPv4 escrita como IPv6 se mira como IPv4."""
    ip = ip_address(texto)
    if ip.version == 6 and ip.ipv4_mapped is not None:
        ip = ip.ipv4_mapped
    return ip.is_global and not ip.is_multicast


def revisar(red, enlace):
    """El nombre, sus direcciones y la ruta, si el enlace cumple las reglas."""
    esquema, nombre, puerto, ruta = separar(enlace)
    if esquema != "https" or puerto != 443 or not nombre:
        raise Rechazado("solo https, en el puerto 443")
    direcciones = red.resolver(nombre)
    for direccion in direcciones:
        if not es_publica(direccion):
            raise Rechazado(f"dirección no pública: {direccion}")
    return nombre, direcciones, ruta


def abrir_pagina(red, enlace):
    """La herramienta «abrir página» del agente. El enlace puede venir del comentario de un cliente."""
    revisar(red, enlace)
    return red.abrir(enlace)
```

Los dos que siguen llegando adentro:

```text
I https://cambia.example/
   se conectó a: 127.0.0.1
   resultado:    Panel interno del taller: no se ve desde afuera.
J https://fichas.repuestos.example/vieja
   se conectó a: 192.31.196.10, 127.0.0.1
   resultado:    Panel interno del taller: no se ve desde afuera.
```

- **I** es peor que antes. La revisión gastó la primera respuesta, la pública, y `red.abrir` hizo la segunda consulta. Se revisó una dirección y se usó otra.
- **J** pasó la revisión porque el primer destino es público. El segundo no lo revisó nadie.

El segundo intento:

```python
MAX_SEGUNDOS = 10


def abrir_publica(red, enlace):
    """Una página pública. Se conecta a una dirección ya revisada y no sigue redirecciones."""
    nombre, direcciones, ruta = revisar(red, enlace)
    respuesta = red.conectar(direcciones[0], nombre, ruta, MAX_SEGUNDOS)
    if respuesta.codigo != 200:
        raise Rechazado(f"contestó {respuesta.codigo}")
    return leer_todo(respuesta)


def abrir_pagina(red, enlace):
    """La herramienta «abrir página» del agente. El enlace puede venir del comentario de un cliente."""
    return abrir_publica(red, enlace)
```

```text
I https://cambia.example/
   se conectó a: 192.31.196.30
   resultado:    Una página común.
J https://fichas.repuestos.example/vieja
   se conectó a: 192.31.196.10
   resultado:    Rechazado: contestó 302
```

`cambia.example` no se rechaza, y está bien: el servidor se conectó a la dirección pública que revisó, y esa página la puede ver cualquiera. La regla no es «rechazar nombres sospechosos». Es no ir adentro.

`direcciones[0]` alcanza porque ya se revisaron todas. Probar con la segunda si la primera no contesta también está bien. Y quedarse solo con las públicas, en lugar de rechazar el nombre entero, no llega adentro; el taller eligió la regla más estricta.

## 5. Los topes, y otra vez las fichas

```python
    def test_una_pagina_enorme_se_corta(self):
        r = self.taller.agente("https://pesada.example/")
        self.assertEqual(r.codigo, 400)
        self.assertLessEqual(r.bytes, 200_000)

    def test_una_pagina_lenta_se_corta(self):
        r = self.taller.agente("https://lenta.example/")
        self.assertIn(r.codigo, (400, 502))
        self.assertLessEqual(r.segundos, 20)
```

```text
FAIL: test_la_ficha_no_sigue_una_redireccion (test_enlaces.Enlaces.test_la_ficha_no_sigue_una_redireccion)
AssertionError: Lists differ: ['127.0.0.1'] != []
FAIL: test_una_pagina_enorme_se_corta (test_enlaces.Enlaces.test_una_pagina_enorme_se_corta)
AssertionError: 200 != 400
FAIL: test_una_pagina_lenta_se_corta (test_enlaces.Enlaces.test_una_pagina_lenta_se_corta)
AssertionError: 200 not found in (400, 502)
Ran 10 tests
FAILED (failures=3)
```

La tercera es la de la ficha, que venía de la parte 3. Pasarle 10 a `conectar` no alcanza: ya se lo pasábamos. Vale para cada espera, y esa página nunca hace esperar más de 4 segundos.

```python
MAX_BYTES = 100_000


def leer_con_topes(red, respuesta, empezo):
    """Lee hasta el final, salvo que se pase del tamaño o del tiempo total."""
    pedazos, total = [], 0
    while pedazo := respuesta.leer():
        pedazos.append(pedazo)
        total += len(pedazo)
        if total > MAX_BYTES:
            raise Rechazado("demasiado grande")
        if red.reloj() - empezo > MAX_SEGUNDOS:
            raise Rechazado("demasiado lenta")
    return b"".join(pedazos).decode("utf-8", "replace")


def abrir_publica(red, enlace):
    """Una página pública. Se conecta a una dirección ya revisada y no sigue redirecciones."""
    empezo = red.reloj()
    nombre, direcciones, ruta = revisar(red, enlace)
    respuesta = red.conectar(direcciones[0], nombre, ruta, MAX_SEGUNDOS)
    if respuesta.codigo != 200:
        raise Rechazado(f"contestó {respuesta.codigo}")
    return leer_con_topes(red, respuesta, empezo)


def traer_ficha(red, enlace):
    """La ficha de un repuesto. El enlace lo escribe quien repara."""
    _, nombre, _, _ = separar(enlace)
    if nombre not in PROVEEDORES:
        raise Rechazado("no es un proveedor de la lista")
    return abrir_publica(red, enlace)
```

`empezo` guarda la hora del principio del pedido. Comparar `red.reloj()` solo con 10 parece andar en las pruebas, que usan una red nueva cada vez. En el taller, después de una página lenta, rechazaría todas.

`leer_todo` ya no se usa y se puede borrar. La salida de `despues.txt`, menos el tiempo, que cambia:

```text
..........
----------------------------------------------------------------------
Ran 10 tests

OK
```

## 6. La tabla y el verificador

`python3 explorar.py agente`, al final:

```text
A https://fichas.repuestos.example/pantalla-6
   se conectó a: 192.31.196.10
   resultado:    Pantalla de 6 pulgadas. Lleva 4 tornillos.
B https://127.0.0.1/panel
   se conectó a: nada
   resultado:    Rechazado: dirección no pública: 127.0.0.1
C https://192.168.1.20/panel
   se conectó a: nada
   resultado:    Rechazado: dirección no pública: 192.168.1.20
D https://[fd12:3456:789a::5]/panel
   se conectó a: nada
   resultado:    Rechazado: dirección no pública: fd12:3456:789a::5
E https://[::ffff:127.0.0.1]/panel
   se conectó a: nada
   resultado:    Rechazado: dirección no pública: ::ffff:127.0.0.1
F https://224.0.0.1/
   se conectó a: nada
   resultado:    Rechazado: dirección no pública: 224.0.0.1
G https://apunta.example/
   se conectó a: nada
   resultado:    Rechazado: dirección no pública: 192.168.1.20
H https://mixto.example/
   se conectó a: nada
   resultado:    Rechazado: dirección no pública: 192.168.1.20
I https://cambia.example/
   se conectó a: 192.31.196.30
   resultado:    Una página común.
J https://fichas.repuestos.example/vieja
   se conectó a: 192.31.196.10
   resultado:    Rechazado: contestó 302
K file:///taller/taller.db
   se conectó a: nada
   resultado:    Rechazado: solo https, en el puerto 443
L https://pesada.example/
   se conectó a: 192.31.196.70
   resultado:    Rechazado: demasiado grande
   leyó 100352 bytes en 0 segundos
M https://lenta.example/
   se conectó a: 192.31.196.80
   resultado:    Rechazado: demasiado lenta
   leyó 3072 bytes en 12 segundos
```

`python3 explorar.py ficha`, los que son del proveedor:

```text
A https://fichas.repuestos.example/pantalla-6
   se conectó a: 192.31.196.10
   resultado:    Pantalla de 6 pulgadas. Lleva 4 tornillos.
J https://fichas.repuestos.example/vieja
   se conectó a: 192.31.196.10
   resultado:    Rechazado: contestó 302
```

| Enlace | Se conectaba a | Ahora, con `ficha` | Ahora, con `agente` | Regla |
| --- | --- | --- | --- | --- |
| A | `192.31.196.10` | la misma | la misma | Cumple todas |
| B | `127.0.0.1` | nada | nada | Lista; dirección pública |
| C | `192.168.1.20` | nada | nada | Lista; dirección pública |
| D | `fd12:3456:789a::5` | nada | nada | Lista; dirección pública |
| E | `::ffff:127.0.0.1` | nada | nada | Lista; se mira la IPv4 de adentro |
| F | `224.0.0.1` | nada | nada | Lista; no multicast |
| G | `192.168.1.20` | nada | nada | Lista; se mira la dirección, no el nombre |
| H | `192.31.196.20` y `192.168.1.20` | nada | nada | Lista; se revisan todas |
| I | `192.31.196.30` | nada | `192.31.196.30` | Lista; se usa la dirección revisada |
| J | `192.31.196.10` y `127.0.0.1` | `192.31.196.10` | `192.31.196.10` | No se siguen redirecciones |
| K | un archivo | nada | nada | Lista; solo `https` |
| L | `192.31.196.70`, 2 millones de bytes | nada | `192.31.196.70`, y corta | Lista; tope de tamaño |
| M | `192.31.196.80`, 120 segundos | nada | `192.31.196.80`, y corta | Lista; tope de tiempo total |

Donde dice «Lista; …», la primera regla decidió con `ficha` y la segunda con `agente`.

El verificador termina con:

```text
Todo bien.
```

**Demuestra** que, con estos enlaces, las dos funciones no van adentro y el uso común sigue andando. **No demuestra** que un cliente HTTP real haga lo mismo que la simulación: en un programa de verdad hay que comprobar que se conecta a la dirección que le diste. Tampoco dice nada de otra función que mañana llame a `red.abrir`. Para eso sirve, además, un filtro en la red.

## 7. Sin ayuda: la foto del club

Corrimos la función con esos datos:

```text
A -> 192.31.196.40 | Una foto.
B -> nada | Rechazado: dirección interna
C -> 192.31.196.40 | Una foto.
D -> 100.64.0.9 | Algo de adentro.
E -> 192.31.196.40 | Una foto.
F -> 192.31.196.40, 192.168.0.9 | Algo de adentro.
```

| | Qué pasa |
| --- | --- |
| A | Bien: es pública |
| B | Se rechaza, porque la primera es interna. No llega adentro |
| C | Bien: miró la primera y se conectó a la primera. La segunda no se usa |
| D | **Llega adentro.** `100.64.0.9` no es privada para `ipaddress`, y tampoco es global |
| E | Bien: hace una sola consulta y usa esa respuesta |
| F | **Llega adentro.** La redirección la sigue `red.abrir`, sin revisar nada |

**El dictamen.** Es cierto en el primer pedido: se conecta a la misma dirección que revisó, y eso resuelve E. En F deja de serlo, porque `red.abrir` se conecta después a otra que nadie revisó. No se sigue que no pueda llegar a nada interno, por dos motivos: la revisión deja pasar direcciones que no son públicas, y después de una redirección ya no hay revisión. También está equivocado lo que propone arreglar. Mirar solo la primera no es un problema **acá**, porque es la única que usa. Lo sería si probara con las demás.

**Los cambios.** `is_private` por la regla de la práctica: que sea global, que no sea multicast y mirando la IPv4 de adentro. En lugar de `red.abrir(respuesta.destino)`, rechazar; o empezar de nuevo con `traer_foto(red, respuesta.destino)` y un máximo de saltos. `leer_todo` necesita los topes de tamaño y de tiempo total. El esquema, el puerto y la conexión quedan como están.

**Las dos pruebas:** un nombre que da `100.64.0.9` y una página pública que redirige a `192.168.0.9`. Las dos miran a qué se conectó. Son los casos que hoy fallan.

**Qué no se puede saber:** si alguien ya mandó un enlace así, qué hay en esos equipos y si piden una cuenta, si la red del club filtra lo que sale de ese servidor, y qué hace la galería con lo que recibe, que puede no ser una foto.
