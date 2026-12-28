La ropería de un teatro presta vestuario y guarda medidas del cuerpo de quienes actúan. Cada compañía tiene que ver lo suyo, y hoy ve de más. Buscás todos los caminos, los cerrás donde nacen y dejás pruebas que avisen si alguno se vuelve a abrir.

<!-- con-niveles
**Si hiciste solo las clases esenciales, hay una versión más corta.** Hacé las partes 1, 2 y 3, que usan la clase 3. Las partes 4, 5 y 6 usan las clases 1, 2 y 4, para profundizar: podés saltearlas. La esencial lleva unos 80 minutos.
-->

- **Ayuda permitida: documentación.** Valen las clases 1 a 4 y la documentación de Python, de [sqlite3](https://docs.python.org/es/3/library/sqlite3.html) y de [unittest](https://docs.python.org/es/3/library/unittest.html). El asistente es optativo y entra recién cuando terminaste.
- **Dónde se hace.** En tu computadora, con Python 3.9 o posterior. No hay que instalar nada más.
- **A tu ritmo.** Podés cortar entre una parte y otra, y no hay límite de intentos.

## El caso

Caso ficticio, con personas y datos inventados. La ropería de un teatro le presta vestuario a compañías de afuera. Cada préstamo guarda la obra, la prenda, los días, la seña y las medidas de quien la va a usar. Hay tres roles:

- **compañía:** pide vestuario para sus obras. Hay dos cuentas, `Telón de Barro` y `La Otra Pata`;
- **costurera:** adapta las prendas de todas las compañías;
- **encargada:** entrega el vestuario y lo recibe de vuelta.

Estas son las reglas del teatro:

1. Una compañía ve, busca, cuenta, descarga y cambia solo sus préstamos. Si pide uno ajeno por su número, la aplicación contesta `404`, igual que si no existiera.
2. La costurera y la encargada ven los préstamos de todas las compañías.
3. Las medidas las cambian la compañía, en sus préstamos, y la costurera, en cualquiera. La encargada no.
4. Solo una compañía pide un préstamo, y queda a su nombre. La obra lleva entre 1 y 80 caracteres, sin contar los espacios de las puntas. La prenda está en el catálogo. Los días son un número entero entre 1 y 30. La seña es la del catálogo.
5. Solo la encargada anota una devolución y ve los teléfonos de las cuentas.
6. Cada cuenta cambia su propio teléfono, y ningún otro dato suyo.
7. Una ruta que no tiene una regla escrita está cerrada para todas las cuentas.

Cuando un rol no puede hacer algo, la respuesta es `403`. Cuando un dato no sirve, es `400`. En los dos casos, la base queda como estaba.

## Los archivos

- [`roperia.py`](roperia.py): la aplicación, con las fallas puestas a propósito.
- [`pruebas.py`](pruebas.py): para tus pruebas. Trae una escrita.

Bajá los dos desde acá o desde «Archivos de trabajo», más arriba. Armá dos carpetas, `recibido` y `mio`, con una copia de los dos archivos en cada una. En `recibido`, `roperia.py` no se toca. Abrí la terminal en una de ellas y corré `python3 pruebas.py`; en Windows, `py pruebas.py`. Tiene que terminar en `OK`.

La aplicación no usa Flask, así no hay que instalarlo, y no abre ningún puerto. Las rutas se registran con `@ruta`. La función `pedir` hace lo que hacía el cliente de prueba de Flask: manda un pedido en nombre de una cuenta que ya entró, y devuelve el código y la respuesta. Este pedido trae la lista de `Telón de Barro`, que es la cuenta 1:

```python
import roperia

con = roperia.nueva()
print(roperia.pedir(con, 1, "GET", "/prestamos"))
```

Los datos van como texto, igual que los de un formulario: `roperia.pedir(con, 1, "GET", "/prestamo", id="1")`.

## Qué hay que hacer

**1. Los caminos.** Mirá estas seis rutas: `/prestamos`, `/prestamo`, `/buscar`, `/planilla`, `/resumen` y `/medidas`. Por algunas, una compañía llega a préstamos de la otra. Encontralas todas. Para cada una escribí:

- el pedido exacto y desde qué cuenta;
- qué contestó o qué quedó cambiado, y qué dato ajeno se ve o se deduce;
- el renglón del programa que lo permite.

**2. El arreglo.** En `mio`, corregí el programa para que cumpla las reglas 1 y 2 en esas seis rutas.

- Dejá `nueva`, `pedir` y `ruta` con sus nombres y con lo que reciben. Adentro podés cambiar lo que necesites. También seguí contestando con las mismas formas: una lista de préstamos, un préstamo o `{"afuera": número}`.
- Para una compañía, sus préstamos salen de la cuenta que entró. Si el pedido trae otra compañía, no cambia nada. En `/planilla`, la costurera y la encargada siguen eligiendo una compañía con `compania`.
- Guardar medidas en un préstamo que no existe también contesta `404`.

**3. Las pruebas.** En `pruebas.py`, escribí pruebas para los caminos que encontraste.

- Cada una tiene que **fallar con el programa recibido y pasar con el tuyo**. Usá el mismo `pruebas.py` en las dos carpetas y anotá qué dio cada una.
- Comprobá también lo que tiene que seguir andando: que cada compañía llega a lo suyo y que el personal llega a todo. Si no, pasaría un programa que rechaza siempre.
- Cuando el pedido cambia algo, mirá la base además de la respuesta. Para eso está `self.prestamo(número)`.

**4. Las rutas y los requisitos<!-- con-niveles  (para profundizar)-->.** Quien hizo la aplicación dejó esta nota:

> Rutas: `/prestamos`, `/prestamo`, `/buscar`, `/resumen`, `/medidas`, `/pedido` y `/mi-cuenta`.

- Sacá la lista del programa y anotá qué rutas faltan en la nota. Para cada una, decí qué regla o qué reglas la alcanzan.
- Escribí un requisito para cada una de las reglas 1, 3, 4, 5, 6 y 7, con la forma de la clase 1: «[quién] no puede [hacer qué], y se nota porque [qué se ve]». Alcanza con un caso de cada regla.

**5. El pedido nuevo<!-- con-niveles  (para profundizar)-->.** Mirá `/pedido`. Corregilo para que cumpla los datos de la regla 4: qué obra, qué prenda, cuántos días y qué seña. Escribí las pruebas, con lo que se rechaza y lo que tiene que entrar. Un título como «¿Y si O'Hara vuelve? 🎭» es correcto. Si el pedido trae una seña, podés rechazarlo o no hacerle caso: lo que importa es que no se guarde.

**6. Los roles<!-- con-niveles  (para profundizar)-->.** Hacé cumplir las reglas 3 a 7 en un solo lugar, antes de llegar a la función de cada ruta. La regla 6 necesita además cuidar qué campos se guardan: si llega uno que no va, podés rechazar el pedido o no hacerle caso. Un número que no existe contesta `404` también en `/devolucion`. Escribí las pruebas, con lo que cada rol puede y lo que no, y una para la regla 7.

## Qué entregás

Un solo texto con las seis partes<!-- con-niveles , o las tres primeras en la versión esencial-->: los caminos, `roperia.py` corregido, tus pruebas con lo que dieron en cada carpeta, y lo de las partes 4 a 6. El programa y las pruebas van una sola vez, con todo adentro.

## Comprobá tu trabajo

Usá «Compará tu solución», más abajo en esta página. Alcanza sola, sin asistente: trae los caminos, un programa que cumple las reglas, unas pruebas completas que podés correr contra el tuyo y las fallas para volver a poner.

1. **Abrila cuando tengas tu trabajo terminado:** contiene la solución. Si querés que un asistente lo revise, hacelo antes.
2. **Compará una parte por vez.** Va en el mismo orden que la consigna, y cada parte dice qué hace falta para que su objetivo quede en **«logrado»**. Las partes 5 y 6 son un solo objetivo.
3. **Buscá en tu trabajo el dato que lo muestra** y comprobalo:
   - **Un camino:** volvé a hacer el pedido en `recibido`.
   - **Tu programa:** corré tus pruebas y las de la solución.
   - **Tus pruebas:** poné en tu programa una falla por vez y mirá si alguna la nota.
   - **Un requisito:** fijate si podrías escribir la prueba con lo que dice.
4. **Si uno queda en «todavía no»,** corregí esa parte y volvé a comparar. No se promedia.

Está cumplido cuando **los cinco objetivos quedan en «logrado»** y comprobaste un caso de cada uno.<!-- con-niveles  En la versión esencial cuentan los tres primeros.--> Lo decidís vos.

### Si querés una revisión de tu asistente

Es optativa. Te da pistas, y no decide si lo lograste ni aprueba el tramo. El texto para copiar está en «Pedile una revisión a tu asistente». Usalo con tu trabajo terminado y antes de abrir la solución. Sirve uno gratuito.

<!-- con-niveles
- **Completá la línea «Versión que hice»,** cerca del comienzo del texto, con «esencial» o «completa».
-->
- **Cuando te pida el trabajo,** pegá las seis partes<!-- con-niveles , o las tres primeras si hiciste la esencial,--> en un solo mensaje.
- **Por cada objetivo contesta** «logrado» o «todavía no»<!-- con-niveles  (o «no corresponde», si hiciste la esencial)-->, con un caso concreto. Si falta algo, te da una pista y no la solución. Corregí y volvé a pegar tu trabajo entero.

**Puede equivocarse**, también cuando suena seguro: puede decir que ejecutó algo sin haberlo hecho, o dar por logrado algo que no lo está. No le creas sin mirar:

- **Si dice que tu programa falla,** pedile el caso exacto. Escribilo como prueba y correlo.
- **Si dice que una prueba tuya no muestra nada,** preguntale qué programa malo la pasa igual. Hacé ese cambio en el tuyo y probá.
- **Si dice «logrado»,** comprobá un caso vos, como en el paso 3 de arriba.
- Si no coincide con lo que dijo, vale lo que comprobaste. Mostráselo y pedile que revise.
- Si inventa reglas, te da la solución o sigue confundido, empezá un chat nuevo o seguí sin él.

## Si te trabás

- **No encontrás otro camino.** Mirá dónde nace la compañía en cada consulta: ¿de la cuenta que entró, del pedido o de ningún lado? Volvé a la [lectura 1 de la clase 3](../../clases/03-de-quien-es-esta-reparacion/lectura-1.md).
- **La consulta nombra a la compañía y muestra de más igual.** Leé cómo se agrupan `AND` y `OR`. Volvé a la [lectura 2 de la clase 3](../../clases/03-de-quien-es-esta-reparacion/lectura-2.md).
- **La prueba da `ERROR` en lugar de `FAIL`.** El programa se cortó antes de llegar a lo que querías comprobar. Leé el último renglón del aviso. Volvé a la [lectura 2 de la clase 2](../../clases/02-el-servidor-no-puede-confiar/lectura-2.md).
- **El requisito te queda vago.** Fijate si «se nota porque» nombra algo que se ve: un código, una lista o un dato en la base. Volvé a la [lectura 1 de la clase 1](../../clases/01-que-puede-salir-mal/lectura-1.md).
- **No sabés dónde poner los permisos por rol.** Buscá el único lugar por donde pasan todos los pedidos. Volvé a la [lectura 2 de la clase 4](../../clases/04-cada-rol-y-cada-campo/lectura-2.md).
- **No sabés cómo limitar los campos.** Volvé a la [lectura 3 de la clase 4](../../clases/04-cada-rol-y-cada-campo/lectura-3.md).
- **Pasaron veinte minutos y no avanzás.** Dejalo y volvé otro día, o abrí «Compará tu solución» y leé solo la parte en la que estás.

> **Fuente:** el caso, el programa y las pruebas son propios. Buscar un dato entre los de quien entró, de [Insecure Direct Object Reference Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Insecure_Direct_Object_Reference_Prevention_Cheat_Sheet.html), y negar por defecto, de [Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html), de OWASP Cheat Sheet Series, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen con palabras propias. Que un modelo puede presentar con seguridad algo falso está en [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), sección 2.2, en inglés y solo como enlace.
