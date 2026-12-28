Un club recibe fotos, enlaces y pedidos de análisis de gente que cree haber encontrado un meteorito. Usa una clave de un laboratorio y paquetes que escribieron otras personas. Decidís qué hacer con lo que ya se escapó y arreglás la aplicación para que confíe solo en lo que comprobó.

<!-- con-niveles
**Si hiciste solo las clases esenciales, hay una versión más corta.** Hacé las partes 1 y 2, que usan las clases 13 y 14. Las partes 3, 4 y 5 usan las clases 11, 12 y 15, para profundizar: podés saltearlas. La esencial lleva unos 80 minutos, y la completa, unos 180.
-->

- **Ayuda permitida: documentación.** Valen las clases 11 a 15 y la documentación de Python, de [ipaddress](https://docs.python.org/es/3/library/ipaddress.html), [sqlite3](https://docs.python.org/es/3/library/sqlite3.html) y [json](https://docs.python.org/es/3/library/json.html). El asistente es optativo y entra recién cuando terminaste.
- **Dónde se hace.** En tu computadora, con Python 3.9 o posterior, y en un archivo de texto. No hay que instalar nada: los paquetes de la parte 2 son inventados.
- **A tu ritmo.** Podés cortar entre una parte y otra, y no hay límite de intentos.

## El caso

Caso ficticio, con personas, claves y paquetes inventados. **Las salidas de los comandos están preparadas para el caso.** Un club de meteoritos ayuda a saber si una piedra vino del espacio. Cada persona con cuenta carga su piedra, sube fotos, deja el enlace de una página donde habló de ella y pide un análisis. El análisis lo hace un laboratorio de afuera, que acepta los pedidos que traen la clave del club. Cada cuenta tiene un cupo de análisis.

El club puede estar unos días sin pedir análisis. Lo que no quiere es que otra persona los pida en su nombre.

### Las claves

Las claves del laboratorio empiezan con `mto_`. Acá se escriben recortadas. El repositorio es privado: lo leen las cuatro personas que programan. Hoy es 1 de diciembre de 2026.

```text
$ git grep -n "mto_"
claves.ejemplo.env:1:CLAVE_LABORATORIO=mto_CAMBIAR_ESTA_CLAVE
meteoritos.py:19:        self.clave = entorno.get("CLAVE_LABORATORIO", "mto_h7Rk…jQk3")

$ git log --all --oneline --name-status -G"mto_"
e5c0b71 Clave nueva, página de la piedra y registro
M       meteoritos.py
90d2fa4 Ejemplo de configuración
A       claves.ejemplo.env
3b7e418 Primera versión
A       meteoritos.py
```

- `3b7e418` es de mayo. Traía escrita otra clave, `mto_Zt4c…pV8w`. En ese momento no existían la página de la piedra ni el registro.
- `e5c0b71` es de octubre. Cambió esa clave por `mto_h7Rk…jQk3`, y agregó la página de la piedra y el registro. Desde ese día, cada dueña o dueño de una piedra abre su página.
- `registro.txt`, el registro, no está en Git. Los domingos se copia a una carpeta compartida que leen doce personas del club. Tiene renglones como `ana pidió un análisis con la clave mto_h7Rk…jQk3`.
- En una computadora vieja apareció una nota con una tercera clave, `mto_q9Bd…Zn1x`.

El laboratorio muestra esto:

| Clave | Estado | Prueba de hoy |
| --- | --- | --- |
| `mto_h7Rk…jQk3` | activa | la acepta |
| `mto_Zt4c…pV8w` | activa | la acepta |
| `mto_q9Bd…Zn1x` | revocada en julio | la rechaza |

La aplicación usa solo la primera.

### Los paquetes

Otro programa del club hace las miniaturas de las fotos y las etiquetas. Su `requirements.txt` dice esto:

```text
imagen-chica==2.9.1 --hash=sha256:a0791f27e56cd0480252dceffbd3cb74fe65748c64390ac76bcbaf9f27c68380
mapa-facil==1.4.0
etiquetas-web==0.8.2 --hash=sha256:90664b46a7ef56f1d5b0e2b9f5d22422637860f33a509cd016991fd464e95886
```

`imagen-chica` usa además `numeros-rapidos`, que no está en la lista. En la computadora del club está instalada la 3.1.4.

Olga bajó cada archivo desde la página de su proyecto, comparó el hash con el que muestra el proyecto y lo anotó en una hoja que solo ella puede cambiar:

| Paquete | SHA-256 |
| --- | --- |
| `imagen-chica` 2.9.1 | `a0791f27e56cd0480252dceffbd3cb74fe65748c64390ac76bcbaf9f27c68380` |
| `imagen-chica` 2.10.0 | `51a3b6e037c53512455820643fbaa0ceda6c6aafdb56ac0b88c74ff5f6dec55c` |
| `numeros-rapidos` 3.1.4 | `a61a5ec17c3aefd4755fb63834958a16907a9c343d5baa5bf04e3d891553c9d6` |
| `mapa-facil` 1.4.0 | `ee8b970985dc30a71ec74d547982f61496e9c9aaccb2f6af83bcf77d206cd692` |
| `etiquetas-web` 0.8.2 | `90664b46a7ef56f1d5b0e2b9f5d22422637860f33a509cd016991fd464e95886` |

El club instala desde un espejo donde pueden escribir varias personas. Al probar, pip contestó, recortado:

```text
ERROR: Hashes are required in --require-hashes mode, but they are missing from
some requirements. [...] Add lines like these to your requirements files to
prevent tampering.
    mapa-facil==1.4.0 --hash=sha256:06e2b3528e223703973a3492f15d624cb040c7046a343eaa05b5ecc6eeb8d3ee
```

Alguien propone copiar ese renglón y listo.

También llegaron tres avisos de seguridad:

| Aviso | Paquete y versiones | Gravedad | Qué parte falla | Corregida en |
| --- | --- | --- | --- | --- |
| A | `numeros-rapidos`, anteriores a 3.2.0 | crítica | `leer_tabla`, con un archivo armado a propósito | 3.2.0 |
| B | `imagen-chica`, anteriores a 2.10.0 | media | `abrir`, con una foto armada a propósito: el programa se cuelga | 2.10.0 |
| C | `etiquetas-web`, anteriores a 0.8.0 | alta | `pintar`, con un texto armado a propósito | 0.8.0 |

Buscaron en el programa del club y adentro de los paquetes instalados. A `abrir` la llama el programa con cada foto que sube cualquier cuenta. A `pintar`, con el nombre de cada piedra. A `leer_tabla` no la llama nadie: `imagen-chica` usa solo `redondear`. La 2.10.0 usa la misma `numeros-rapidos`, y de ese paquete Olga todavía no revisó una versión nueva.

### La aplicación

Lo que quiere el club:

1. La clave viene de la configuración, con el nombre `CLAVE_LABORATORIO`. Si falta, está vacía o es la del ejemplo, la aplicación no arranca, y dice cuál falta sin mostrar ningún valor.
2. Ninguna clave aparece en una respuesta ni en el registro, tampoco cuando algo falla.
3. La página de una piedra pide el resultado a `GET /resultado?piedra=…`, en la propia aplicación, y no al laboratorio. Esa ruta contesta el texto del laboratorio a quien trajo la piedra. A otra cuenta le contesta `404`.

<!-- con-niveles Para profundizar, las--><!-- sin-niveles -->Las<!-- /sin-niveles --> **fotos**:

4. Una foto se guarda en la carpeta de fotos con un nombre al azar que elige el servidor. El nombre que llega no se usa para guardar. Al devolverla, un nombre que no sea de esos contesta `404`.
5. Se guardan solo fotos PNG y JPG. Tienen que coincidir la extensión, en mayúsculas o minúsculas, y los primeros bytes: `89 50 4E 47 0D 0A 1A 0A` en PNG, `FF D8 FF` en JPG. Si no, `400`. Más de 2 000 000 bytes, `413`. Lo rechazado no queda en el disco.
6. Al devolver una foto, el servidor dice de qué tipo es según lo que comprobó, `image/png` o `image/jpeg`, y agrega `X-Content-Type-Options: nosniff`.

Las **direcciones** de `/enlace`:

7. Solo se buscan páginas `https`. El nombre se consulta una vez. **Todas** las direcciones que da tienen que ser públicas, y la aplicación se conecta a una de esas. No sigue redirecciones. Deja de leer si pasa de 100 000 bytes. Todo lo que no cumple contesta `400`.

Y las **fallas**:

8. Si no se puede saber cuánto cupo queda, no se pide el análisis. El descuento del cupo y la fila de `analisis` se guardan los dos o ninguno: si el laboratorio falla, ninguno.
9. Ante una falla que nadie esperaba, la respuesta es `500`, con un mensaje general y una referencia. No cuenta nada de adentro.
10. El registro tiene un evento por renglón, en JSON, con `hora` en UTC, `actor`, `accion`, `objeto`, `resultado` (`hecho`, `negado` o `error`) y `referencia`. Se anota cada análisis pedido o negado por el cupo, cada foto guardada y cada falla inesperada, con la misma referencia que vio la persona. No lleva claves ni el mensaje de la excepción.

## Los archivos

- [`meteoritos.py`](meteoritos.py): la aplicación, con las fallas puestas a propósito.
- [`pruebas.py`](pruebas.py): para tus pruebas. Trae una escrita, y un laboratorio y una red de mentira.

Bajá los dos desde acá o desde «Archivos de trabajo», más arriba. Armá dos carpetas, `recibido` y `mio`, con una copia de los dos archivos en cada una. En `recibido`, `meteoritos.py` no se toca. Abrí la terminal en una de ellas y corré `python3 pruebas.py`; en Windows, `py pruebas.py`. Tiene que terminar en `OK`.

La aplicación no usa Flask, así no hay que instalarlo, no abre ningún puerto y no se conecta a internet. `self.pedir(cuenta, método, camino, …)` manda un pedido de alguien que ya entró. Con `self.laboratorio.anda = False`, el laboratorio deja de contestar. En `self.red.nombres` y `self.red.paginas` ponés qué contesta cada nombre y cada dirección, y `self.red.visitas` dice a cuáles se conectó.

## Qué hay que hacer

**1. La clave.**

- **a.** Para cada una de las tres claves: quién pudo verla, y si hoy sirve.
- **b.** Escribí en orden qué se hace con cada una, cómo se comprueba y qué cuesta. Contestá también si alcanza con borrarla de los archivos o con reescribir la historia de Git.
- **c.** En `mio`, corregí la aplicación para que cumpla las reglas 1 a 3. `Club` sigue recibiendo lo mismo, y `clave` sigue siendo el nombre donde la guarda.
- **d.** Escribí pruebas que **fallen con el programa recibido y pasen con el tuyo**. Una tiene que recorrer las respuestas y el registro buscando la **forma** de una clave, `mto_` y 32 letras o números, también cuando el laboratorio falla.

**2. Los paquetes.**

- **a.** Para cada aviso: si es tu versión, si el programa llega a esa parte y con qué datos. Decidí cuál se atiende primero y qué se hace con los otros dos. En el que quede para después, qué te haría volver a mirarlo.
- **b.** Escribí el `requirements.txt` como tiene que quedar, con el aviso que atendiste ya resuelto.
- **c.** Contestá la propuesta de copiar el renglón de pip. ¿Qué va a pasar al instalar desde el espejo con tu archivo, si el espejo no cambió? ¿Qué hacés entonces?
- **d.** En la computadora del club ya hay un entorno con estos paquetes. ¿Alcanza con repetir la instalación ahí? ¿Cómo comprobás que la actualización arregló la falla?
- **e.** Un asistente propone instalar `fecha-corta` para escribir una fecha como `1/12/2026`. ¿Qué cuatro cosas mirás antes de instalar un paquete, y qué contestás en este caso?

**3. Las fotos<!-- con-niveles  (para profundizar)-->.** Corregí `subir` y `ver` para que cumplan las reglas 4 a 6, con sus pruebas. Las que buscan un rechazo miran también el disco.

**4. Las direcciones<!-- con-niveles  (para profundizar)-->.** Corregí `enlace` para que cumpla la regla 7, con sus pruebas. Miran `self.red.visitas`, además de la respuesta.

**5. Las fallas<!-- con-niveles  (para profundizar)-->.** Corregí `pedir` y `analisis` para que cumplan las reglas 8 a 10, con sus pruebas. Para provocar una falla podés apagar el laboratorio o cambiarle el nombre a una tabla: `self.club.con.execute("ALTER TABLE cupos RENAME TO otra")`. También puede faltar la fila de una cuenta: `self.club.con.execute("DELETE FROM cupos WHERE cuenta = 'ana'")`.

## Qué entregás

Un solo texto con las cinco partes<!-- con-niveles , o las dos primeras en la versión esencial-->: tus respuestas, `meteoritos.py` corregido y tus pruebas con lo que dieron en cada carpeta. El programa y las pruebas van una sola vez, con todo adentro.

## Comprobá tu trabajo

Usá «Compará tu solución», más abajo en esta página. Alcanza sola, sin asistente: trae las respuestas, un programa que cumple, unas pruebas completas que podés correr contra el tuyo y las fallas para volver a poner.

1. **Abrila cuando tengas tu trabajo terminado:** contiene la solución. Si querés que un asistente lo revise, hacelo antes.
2. **Compará una parte por vez.** Va en el mismo orden que la consigna, y cada parte dice qué hace falta para que su objetivo quede en **«logrado»**.
3. **Buscá en tu trabajo el dato que lo muestra** y comprobalo:
   - **Quién pudo ver una clave:** buscá en el caso el lugar donde estuvo.
   - **Una versión:** comparala por partes, como números.
   - **Un hash:** comparalo con la hoja de Olga, por lo menos los primeros ocho signos y los últimos ocho.
   - **Tu programa:** corré tus pruebas y las de la solución.
   - **Tus pruebas:** poné en tu programa una falla por vez y mirá si alguna la nota.
4. **Si uno queda en «todavía no»,** corregí esa parte y volvé a comparar. No se promedia.

Está cumplido cuando **los cinco objetivos quedan en «logrado»** y comprobaste un caso de cada uno.<!-- con-niveles  En la versión esencial cuentan los dos primeros.--> Lo decidís vos.

### Si querés una revisión de tu asistente

Es optativa. Te da pistas, y no decide si lo lograste ni aprueba el tramo. El texto para copiar está en «Pedile una revisión a tu asistente». Usalo con tu trabajo terminado y antes de abrir la solución. Sirve uno gratuito.

<!-- con-niveles
- **Completá la línea «Versión que hice»,** cerca del comienzo del texto, con «esencial» o «completa».
-->
- **Cuando te pida el trabajo,** pegá las cinco partes<!-- con-niveles , o las dos primeras si hiciste la esencial,--> en un solo mensaje.
- **Por cada objetivo contesta** «logrado» o «todavía no»<!-- con-niveles  (o «no corresponde», si hiciste la esencial)-->, con un caso concreto. Si falta algo, te da una pista y no la solución. Corregí y volvé a pegar tu trabajo entero.

**Puede equivocarse**, también cuando suena seguro: puede decir que ejecutó algo sin haberlo hecho, o dar por logrado algo que no lo está. No le creas sin mirar:

- **Si dice que tu programa falla,** pedile el caso exacto. Escribilo como prueba y correlo.
- **Si dice que una prueba tuya no muestra nada,** preguntale qué programa malo la pasa igual. Hacé ese cambio en el tuyo y probá.
- **Si dice «logrado»,** comprobá un caso vos, como en el paso 3 de arriba.
- Si no coincide con lo que dijo, vale lo que comprobaste. Mostráselo y pedile que revise.
- Si inventa reglas, te da la solución o sigue confundido, empezá un chat nuevo o seguí sin él.

## Si te trabás

- **No sabés quién pudo ver una clave.** Anotá cada lugar donde estuvo y quién abre ese lugar. Volvé a la [lectura 1 de la clase 13](../../clases/13-secretos-que-no-viajan/lectura-1.md).
- **No sabés por dónde empezar con las claves.** Preguntate qué inutiliza todas las copias a la vez. Volvé a la [lectura 3 de la clase 13](../../clases/13-secretos-que-no-viajan/lectura-3.md).
- **No sabés qué hash anotar.** Preguntate de qué archivo salió cada uno. Volvé a la [lectura 2 de la clase 14](../../clases/14-lo-que-instalas-tambien-es-tu-aplicacion/lectura-2.md).
- **No sabés qué aviso va primero.** Hacé las tres preguntas en orden. Volvé a la [lectura 3 de la clase 14](../../clases/14-lo-que-instalas-tambien-es-tu-aplicacion/lectura-3.md).
- **Una foto se guarda afuera de la carpeta.** Volvé a la [lectura 1 de la clase 11](../../clases/11-archivos-que-suben-otras-personas/lectura-1.md).
- **La comprobación pasa y la conexión va a otro lado.** Contá cuántas veces preguntás el nombre. Volvé a la [lectura 3 de la clase 12](../../clases/12-cuando-el-servidor-busca-una-direccion/lectura-3.md).
- **Queda el cupo descontado y no hay análisis.** Volvé a la [lectura 2 de la clase 15](../../clases/15-fallar-sin-abrir-la-puerta/lectura-2.md).
- **Pasaron veinte minutos y no avanzás.** Dejalo y volvé otro día, o abrí «Compará tu solución» y leé solo la parte en la que estás.

> **Fuente:** el caso, los programas, los avisos y las pruebas son propios. Revocar antes de borrar, de [Secrets Management](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html), de OWASP Cheat Sheet Series, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen con palabras propias. El mensaje de pip y cómo se usan los hashes, de [Secure installs](https://pip.pypa.io/en/stable/topics/secure-installs/), de pip, en inglés y solo como enlace. Que un modelo puede presentar con seguridad algo falso está en [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), sección 2.2, en inglés y solo como enlace.
