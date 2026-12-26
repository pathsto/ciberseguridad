---
original: bbfcbc978b38
---
# Solution: what the workshop connects to

The outputs are real: they come from the log of this lab’s automatic test, on 26 December 2026, on Ubuntu 24.04 with Python 3.12.3 and Flask 3.1.3. That test runs the programs on this page again and compares. The addresses and the seconds are those of the simulated network: nothing connected to anywhere. It was not tested on Windows or on a Mac, and the workshop’s pages were not opened in a browser.

Your programs do not have to be the same as these. What matters is what the server connects to and that ordinary use keeps working.

## 1. Which address is public

1. In lower case and with exact equality. It does not want part of the name, or how it ends, to be compared.
2. No. It also asks for the addresses the DNS gave to be checked, and for the client to connect only to those, without a second query.
3. All of them, the IPv4 ones (`A`) and the IPv6 ones (`AAAA`). You have to connect to one of the checked ones.
4. In `100.64.0.0/10`, the shared space.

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

`is_global` is not enough for `224.0.0.1`: it gives true and it is not a public computer. `100.64.0.9` shows why it is better to ask for `is_global` and not `is_private`. `::ffff:127.0.0.1` gives false in this version; taking out the IPv4 address inside avoids depending on that.

It does **not demonstrate** that there are no other odd addresses. For example, `64:ff9b::7f00:1` gives true for `is_global`. It is from a block that translates from IPv6 to IPv4, and on a network that has that translator it has to be rejected too.

## 2. What happens today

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

- It got where it should not in **B, C, D, E, G, H, J and K**. In F it tried, and nobody answered.
- **H** connected first to the public address. As it did not answer, it tried the other one.
- **L and M** touch nothing internal, and keep the server busy.
- **I** connects to the public address today, and it looks as if nothing happens. It made a single query. Part 4 shows what happens when someone adds a check.

It **demonstrates** where the server goes with these links. It does **not demonstrate** that anyone has used them.

## 3. The list of suppliers

Both tests go inside the `Enlaces` class:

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

The lines that matter from `antes-lista.txt`, taken out with `grep -E "^(FAIL|ERROR|AssertionError|Ran|OK)"`:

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

In `enlaces.py`:

```python
PROVEEDORES = {"fichas.repuestos.example"}


def traer_ficha(red, enlace):
    """La ficha de un repuesto. El enlace lo escribe quien repara."""
    _, nombre, _, _ = separar(enlace)
    if nombre not in PROVEEDORES:
        raise Rechazado("no es un proveedor de la lista")
    return red.abrir(enlace)
```

With the list, these are the only ones that get through:

```text
A https://fichas.repuestos.example/pantalla-6
   se conectó a: 192.31.196.10
   resultado:    Pantalla de 6 pulgadas. Lleva 4 tornillos.
J https://fichas.repuestos.example/vieja
   se conectó a: 192.31.196.10, 127.0.0.1
   resultado:    Panel interno del taller: no se ve desde afuera.
```

The other eleven give `Rechazado: no es un proveedor de la lista` (it is not a supplier on the list), with no connection. **J** belongs to the supplier on the list and ends up at `127.0.0.1`: the list decided the first request, and the response chose the second. That is why `test_la_ficha_no_sigue_una_redireccion` stays red. The agent’s model test is also still red, as that function has not been touched yet.

## 4. No list: check and connect

The test, with the list of links above the class:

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

Eight of the nine fail: `cambia.example` passes before the fix. The other two failures are the one left from part 3 and the agent’s model test.

The first attempt:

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

The two that still get inside:

```text
I https://cambia.example/
   se conectó a: 127.0.0.1
   resultado:    Panel interno del taller: no se ve desde afuera.
J https://fichas.repuestos.example/vieja
   se conectó a: 192.31.196.10, 127.0.0.1
   resultado:    Panel interno del taller: no se ve desde afuera.
```

- **I** is worse than before. The check used up the first answer, the public one, and `red.abrir` made the second query. One address was checked and another was used.
- **J** passed the check because the first destination is public. Nobody checked the second.

The second attempt:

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

`cambia.example` is not rejected, and that is right: the server connected to the public address it checked, and anyone can see that page. The rule is not “reject suspicious names”. It is not to go inside.

`direcciones[0]` is enough because all of them have already been checked. Trying the second if the first does not answer is fine too. And keeping only the public ones, instead of rejecting the whole name, does not get inside; the workshop chose the stricter rule.

## 5. The limits, and the data sheets again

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

The third is the one about the data sheet, left over from part 3. Passing 10 to `conectar` is not enough: we were already passing it. It applies to each wait, and that page never makes you wait more than 4 seconds.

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

`empezo` keeps the time at which the request started. Comparing `red.reloj()` with just 10 seems to work in the tests, which use a new network each time. In the workshop, after one slow page, it would reject every page.

`leer_todo` is no longer used and can be deleted. The output of `despues.txt`, minus the time, which changes:

```text
..........
----------------------------------------------------------------------
Ran 10 tests

OK
```

## 6. The table and the checker

`python3 explorar.py agente`, at the end:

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

`python3 explorar.py ficha`, the supplier’s ones:

```text
A https://fichas.repuestos.example/pantalla-6
   se conectó a: 192.31.196.10
   resultado:    Pantalla de 6 pulgadas. Lleva 4 tornillos.
J https://fichas.repuestos.example/vieja
   se conectó a: 192.31.196.10
   resultado:    Rechazado: contestó 302
```

| Link | It connected to | Now, with `ficha` | Now, with `agente` | Rule |
| --- | --- | --- | --- | --- |
| A | `192.31.196.10` | the same | the same | Meets them all |
| B | `127.0.0.1` | nothing | nothing | List; public address |
| C | `192.168.1.20` | nothing | nothing | List; public address |
| D | `fd12:3456:789a::5` | nothing | nothing | List; public address |
| E | `::ffff:127.0.0.1` | nothing | nothing | List; look at the IPv4 address inside |
| F | `224.0.0.1` | nothing | nothing | List; not multicast |
| G | `192.168.1.20` | nothing | nothing | List; look at the address, not the name |
| H | `192.31.196.20` and `192.168.1.20` | nothing | nothing | List; check them all |
| I | `192.31.196.30` | nothing | `192.31.196.30` | List; use the checked address |
| J | `192.31.196.10` and `127.0.0.1` | `192.31.196.10` | `192.31.196.10` | Redirects are not followed |
| K | a file | nothing | nothing | List; only `https` |
| L | `192.31.196.70`, 2 million bytes | nothing | `192.31.196.70`, and it cuts off | List; size limit |
| M | `192.31.196.80`, 120 seconds | nothing | `192.31.196.80`, and it cuts off | List; total time limit |

Where it says “List; …”, the first rule decided with `ficha` and the second with `agente`.

The checker ends with:

```text
Todo bien.
```

It **demonstrates** that, with these links, the two functions do not go inside and ordinary use keeps working. It does **not demonstrate** that a real HTTP client does the same as the simulation: in a real program you have to check that it connects to the address you gave it. Nor does it say anything about another function that calls `red.abrir` tomorrow. For that, a filter on the network is useful as well.

## 7. No help: the club’s photo

We ran the function with that data:

```text
A -> 192.31.196.40 | Una foto.
B -> nada | Rechazado: dirección interna
C -> 192.31.196.40 | Una foto.
D -> 100.64.0.9 | Algo de adentro.
E -> 192.31.196.40 | Una foto.
F -> 192.31.196.40, 192.168.0.9 | Algo de adentro.
```

| | What happens |
| --- | --- |
| A | Fine: it is public |
| B | It is rejected, because the first one is internal. It does not get inside |
| C | Fine: it looked at the first and connected to the first. The second is not used |
| D | **It gets inside.** `100.64.0.9` is not private for `ipaddress`, and it is not global either |
| E | Fine: it makes a single query and uses that answer |
| F | **It gets inside.** `red.abrir` follows the redirect, without checking anything |

**The verdict.** It is true of the first request: it connects to the same address it checked, and that solves E. In F it stops being true, because `red.abrir` then connects to another one that nobody checked. It does not follow that it cannot reach anything internal, for two reasons: the check lets through addresses that are not public, and after a redirect there is no check any more. What it proposes to fix is also wrong. Looking only at the first is not a problem **here**, because it is the only one it uses. It would be if it tried the others.

**The changes.** `is_private` for the rule in the practice: it has to be global, not multicast, and looking at the IPv4 address inside. Instead of `red.abrir(respuesta.destino)`, reject; or start again with `traer_foto(red, respuesta.destino)` and a maximum number of hops. `leer_todo` needs the limits on size and total time. The scheme, the port and the connection stay as they are.

**The two tests:** a name that gives `100.64.0.9` and a public page that redirects to `192.168.0.9`. Both look at what was connected to. They are the cases that fail today.

**What you cannot know:** whether anyone has already sent a link like that, what is on those computers and whether they ask for an account, whether the club’s network filters what leaves that server, and what the gallery does with what it receives, which may not be a photo.
