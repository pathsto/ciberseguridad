En una caballeriza, varias personas usan la misma tablet para autorizar gastos. Salen de su cuenta y creen que quedó cerrada. Mostrás qué falla en la sesión, la corregís en el servidor y dejás pruebas que avisen si vuelve a pasar.

<!-- con-niveles
**Si hiciste solo las clases esenciales, hay una versión más corta.** Hacé las partes 1, 2 y 3, que usan la clase 9. Las partes 4 y 5 usan las clases 8 y 10, para profundizar: podés saltearlas. La esencial lleva unos 80 minutos.
-->

- **Ayuda permitida: documentación.** Valen las clases 8 a 10 y la documentación de Python, de [secrets](https://docs.python.org/es/3/library/secrets.html), [hashlib](https://docs.python.org/es/3/library/hashlib.html) y [unittest](https://docs.python.org/es/3/library/unittest.html). El asistente es optativo y entra recién cuando terminaste.
- **Dónde se hace.** En tu computadora, con Python 3.9 o posterior. No hay que instalar nada más.
- **A tu ritmo.** Podés cortar entre una parte y otra, y no hay límite de intentos.

## El caso

Caso ficticio, con personas y datos inventados. Una caballeriza cuida caballos de otras personas. Cada dueña o dueño entra con su correo, ve los gastos de su caballo y los autoriza: el herraje, una vacuna. Lo hace desde su teléfono o desde la tablet que está en la entrada, que usa todo el mundo.

La caballeriza quiere esto. Primero, la **sesión**:

1. Al entrar, la aplicación da un identificador nuevo. El que traía el navegador deja de servir.
2. Salir cierra esa sesión en el servidor. Las que la misma persona tiene en otros aparatos siguen.
3. Cambiar la clave cierra todas las sesiones de esa cuenta. Quien la cambió sigue adentro, con un identificador nuevo.
4. Una sesión vence después de 20 minutos sin uso. También vence a las 6 horas de haber entrado, aunque se use. Lo decide el servidor.
5. Con lo que hay en la tabla `sesiones` no se puede entrar.
6. La cookie no la lee un script, viaja solo por HTTPS y no va en un `POST` que sale de otro sitio.

Después, el **ingreso y la recuperación**<!-- con-niveles  (para profundizar)-->:

7. Al entrar con una clave equivocada y al pedir un enlace, la respuesta es la misma haya o no una cuenta con ese correo: el mismo código y el mismo texto. Al entrar, también el mismo trabajo.
8. A la tercera falla seguida con el mismo correo hay que esperar 20 segundos. Cada falla siguiente duplica la espera, hasta 10 minutos. Mientras dura, la respuesta es `429`, también con la clave correcta, y esos intentos no suman ni la alargan. Entrar bien vuelve la cuenta a cero.
9. El enlace para recuperar la clave vence a los 15 minutos, sirve una vez y solo para la cuenta que lo pidió. Con lo que hay en la tabla `enlaces` no se puede usar. Al cambiar la clave con él, se cierran las sesiones de la cuenta, dejan de servir sus otros enlaces y termina la espera.

Y los **pedidos**<!-- con-niveles  (para profundizar)-->:

10. Un `GET` no cambia ningún gasto ni ninguna clave. Autorizar es un `POST`.
11. Un `POST` se acepta solo si salió de una página de la caballeriza. Vale cuando `Sec-Fetch-Site` dice `same-origin`. Si esa cabecera no viene, vale cuando `Origin` es `https://caballeriza.example`. Si no viene ninguna de las dos, o dicen otra cosa, contesta `403` y no cambia nada.

## Los archivos

- [`caballeriza.py`](caballeriza.py): la aplicación, con las fallas puestas a propósito.
- [`pruebas.py`](pruebas.py): para tus pruebas. Trae una escrita y un navegador de mentira.

Bajá los dos desde acá o desde «Archivos de trabajo», más arriba. Armá dos carpetas, `recibido` y `mio`, con una copia de los dos archivos en cada una. En `recibido`, `caballeriza.py` no se toca. Abrí la terminal en una de ellas y corré `python3 pruebas.py`; en Windows, `py pruebas.py`. Tiene que terminar en `OK`.

La aplicación no usa Flask, así no hay que instalarlo, y no abre ningún puerto. `Navegador`, en `pruebas.py`, guarda la cookie que recibe y la manda en cada pedido. Estos pasos entran con la cuenta de Irma, copian su cookie a otro navegador y miran los gastos desde ahí:

```python
import caballeriza
from pruebas import IRMA, Navegador

servidor = caballeriza.Servidor()
tablet = Navegador(servidor)
print(tablet.entrar(IRMA))
copia = Navegador(servidor, tablet.cookie)
print(copia.pedir("GET", "/gastos"))
```

Hay dos cuentas, la de Irma y la de Saúl. Las claves están en `pruebas.py`. El reloj es `servidor.ahora`, en segundos: para que pasen diez minutos, sumale 600. `servidor.correos` guarda los correos que salieron, y `servidor.trabajo` cuenta cuántas veces se usó la función lenta de las claves.

## Qué hay que hacer

**1. Las seis reglas.** El programa recibido rompe las reglas 1 a 6. Para cada una escribí:

- los pasos que lo muestran, con lo que contestó. Para la 5, qué hay en la tabla; para la 6, la cabecera `Set-Cookie`;
- el renglón, o qué falta y dónde;
- qué puede hacer alguien, y qué tiene que tener para hacerlo.

Un comentario del programa dice «dura 20 minutos». Explicá por qué con eso no se cumple la regla 4.

**2. El arreglo.** En `mio`, corregí el programa para que cumpla las reglas 1 a 6.

- La cookie se sigue llamando `sesion`. Las rutas, los datos que reciben y lo que contestan cuando todo sale bien no cambian.
- Podés cambiar las tablas y agregar funciones. `lenta`, `guardar_clave`, `ahora`, `trabajo` y `correos` quedan como están.
- Las sesiones de una cuenta no tocan las de otra.

**3. Las pruebas.** En `pruebas.py`, escribí pruebas para las reglas 1 a 6.

- Cada una tiene que **fallar con el programa recibido y pasar con el tuyo**. Usá el mismo `pruebas.py` en las dos carpetas y anotá qué dio cada una.
- Comprobá también lo que tiene que seguir: la sesión que se usa cada tanto, la del teléfono cuando se sale en la tablet, la de quien cambió la clave y la de la otra cuenta. Si no, pasaría un programa que cierra siempre todo.

**4. Entrar y recuperar<!-- con-niveles  (para profundizar)-->.** Corregí `/entrar`, `/olvide` y `/recuperar` para que cumplan las reglas 7, 8 y 9. La tabla `intentos` ya está, y nadie la usa. Escribí las pruebas.

**5. El pedido que no quiso<!-- con-niveles  (para profundizar)-->.** Corregí el programa para que cumpla las reglas 10 y 11 en **todas** las rutas, también en las que se agreguen después. Escribí las pruebas. `Navegador.pedir` manda `Sec-Fetch-Site: same-origin`; para mandar otras, pasale `cabeceras`:

```python
tablet.pedir("POST", "/salir", {"Sec-Fetch-Site": "cross-site"})
```

## Qué entregás

Un solo texto con las cinco partes<!-- con-niveles , o las tres primeras en la versión esencial-->: las seis reglas, `caballeriza.py` corregido y tus pruebas con lo que dieron en cada carpeta. El programa y las pruebas van una sola vez, con todo adentro.

## Comprobá tu trabajo

Usá «Compará tu solución», más abajo en esta página. Alcanza sola, sin asistente: trae las fallas, un programa que cumple, unas pruebas completas que podés correr contra el tuyo y las fallas para volver a poner.

1. **Abrila cuando tengas tu trabajo terminado:** contiene la solución. Si querés que un asistente lo revise, hacelo antes.
2. **Compará una parte por vez.** Va en el mismo orden que la consigna, y cada parte dice qué hace falta para que su objetivo quede en **«logrado»**.
3. **Buscá en tu trabajo el dato que lo muestra** y comprobalo:
   - **Una regla rota:** repetí los pasos en `recibido`.
   - **Tu programa:** corré tus pruebas y las de la solución.
   - **Tus pruebas:** poné en tu programa una falla por vez y mirá si alguna la nota.
   - **Una hora:** sumá los segundos que adelantaste.
4. **Si uno queda en «todavía no»,** corregí esa parte y volvé a comparar. No se promedia.

Está cumplido cuando **los cinco objetivos quedan en «logrado»** y comprobaste un caso de cada uno.<!-- con-niveles  En la versión esencial cuentan los tres primeros.--> Lo decidís vos.

### Si querés una revisión de tu asistente

Es optativa. Te da pistas, y no decide si lo lograste ni aprueba el tramo. El texto para copiar está en «Pedile una revisión a tu asistente». Usalo con tu trabajo terminado y antes de abrir la solución. Sirve uno gratuito.

<!-- con-niveles
- **Completá la línea «Versión que hice»,** cerca del comienzo del texto, con «esencial» o «completa».
-->
- **Cuando te pida el trabajo,** pegá las cinco partes<!-- con-niveles , o las tres primeras si hiciste la esencial,--> en un solo mensaje.
- **Por cada objetivo contesta** «logrado» o «todavía no»<!-- con-niveles  (o «no corresponde», si hiciste la esencial)-->, con un caso concreto. Si falta algo, te da una pista y no la solución. Corregí y volvé a pegar tu trabajo entero.

**Puede equivocarse**, también cuando suena seguro: puede decir que ejecutó algo sin haberlo hecho, o dar por logrado algo que no lo está. No le creas sin mirar:

- **Si dice que tu programa falla,** pedile el caso exacto. Escribilo como prueba y correlo.
- **Si dice que una prueba tuya no muestra nada,** preguntale qué programa malo la pasa igual. Hacé ese cambio en el tuyo y probá.
- **Si dice «logrado»,** comprobá un caso vos, como en el paso 3 de arriba.
- Si no coincide con lo que dijo, vale lo que comprobaste. Mostráselo y pedile que revise.
- Si inventa reglas, te da la solución o sigue confundido, empezá un chat nuevo o seguí sin él.

## Si te trabás

- **No sabés cómo mostrar la regla 1.** Empezá con un `Navegador` que ya trae una cookie, puesta por otra persona. Volvé a la [lectura 2 de la clase 9](../../clases/09-la-sesion/lectura-2.md).
- **La sesión vence bien, pero no se renueva cuando se usa.** Son dos plazos distintos y hacen falta dos horas guardadas. Volvé a la [lectura 3 de la clase 9](../../clases/09-la-sesion/lectura-3.md).
- **Si guardás una huella en la tabla, nadie puede entrar.** También hay que sacar la huella de lo que trae la cookie antes de buscar. Volvé a la [lectura 1 de la clase 9](../../clases/09-la-sesion/lectura-1.md).
- **La espera delata qué cuentas existen.** Fijate por qué correo contás. Volvé a la [lectura 2 de la clase 8](../../clases/08-entrar-y-recuperar/lectura-2.md).
- **No sabés cuándo se gasta el enlace.** Volvé a la [lectura 3 de la clase 8](../../clases/08-entrar-y-recuperar/lectura-3.md).
- **No sabés qué cabeceras aceptar.** Volvé a la [lectura 2 de la clase 10](../../clases/10-un-pedido-que-no-quiso/lectura-2.md).
- **Pasaron veinte minutos y no avanzás.** Dejalo y volvé otro día, o abrí «Compará tu solución» y leé solo la parte en la que estás.

> **Fuente:** el caso, el programa y las pruebas son propios. Cambiar el identificador al entrar, los dos plazos y cerrar en el servidor, de [Session Management](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html), de OWASP Cheat Sheet Series, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen con palabras propias. Que un modelo puede presentar con seguridad algo falso está en [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), sección 2.2, en inglés y solo como enlace.
