# Una resolución de referencia

Tu tabla y tus requisitos no tienen que ser iguales a estos. Lo que sí tiene que coincidir: las catorce rutas, quién puede usar cada una y lo que pasó con `/exportar`.

## 1. El primer pedido

Ana ve una sola reparación, la 1. Las otras dos son de Beto. Pedir la lista no cambia nada en la base, y deja un renglón en el registro.

**Lo que esto no demuestra:** que Ana no pueda llegar a las de Beto por otra ruta.

## 2. Las lecturas

**OWASP.**

- Límites de confianza, flujos de datos, data stores, procesos y entidades externas. Suelen ser los puntos por donde se podría atacar, y de ahí sale el paso siguiente.
- *Accounting*: poder rendir cuentas de quién hizo qué.
- Alguien deja afuera de su cuenta a una persona haciendo muchos intentos fallidos. Se parece a la espera de `/entrar`: después de cinco fallos con un nombre, ese nombre espera un minuto.
- Los dos números son difíciles de calcular y dejan afuera el trabajo de arreglar.

**ASVS.**

- 8.1.1 pide reglas por función y por dato. 8.1.2 suma las reglas por campo, para leer y para escribir.
- Lo que está escrito: las cuatro piden que la documentación defina reglas. Que el código las cumpla viene después, desde V8.2.
- El taller no usa la hora, el lugar ni el equipo para decidir un permiso. La hora aparece solo en los vencimientos y en la espera.

## 3. Las catorce rutas

Todas cruzan el límite entre una persona y el programa (L1). En la columna de límites va lo que se suma a eso: haber entrado (L2) y ser de coordinación (L3). El paso a cliente o a personal técnico, en `nueva`, `tomar` y `estado`, no tiene límite propio en el dibujo: acá figura en la última columna. Si lo anotaste como límite, igual que en el ejemplo de `tomar`, está bien.

| Ruta | Quién la usa | Qué datos toca | Límites | Qué comprueba el código |
| --- | --- | --- | --- | --- |
| `/entrar` | Cualquiera | Lee cuentas; crea una sesión | L1 | La contraseña, y cuántos fallos hubo con ese nombre |
| `/recuperar` | Cualquiera | Lee el correo; crea un enlace | L1 | Nada sobre quién pide. Contesta siempre lo mismo |
| `/restablecer/<token>` | Quien tiene el enlace | Cambia la contraseña; borra las sesiones | L1 | Que el enlace exista, no esté usado y no haya vencido |
| `/salud` | Cualquiera | Ninguno: dice si la base responde | L1 | Nada |
| `/salir` | Quien entró | Borra su sesión | L1 y L2 | Que haya sesión |
| `/` | Quien entró | Lee títulos y estados | L1 y L2 | `visibles`: cliente, las suyas; personal técnico, las propias y las que nadie tomó; coordinación, todas |
| `/reparaciones/nueva` | Cliente | Crea una reparación | L1 y L2 | El rol. Lee solo título y detalle: el costo que llegue se ignora |
| `/reparaciones/<int:numero>` | Quien puede verla | Lee la reparación, los comentarios y, salvo personal técnico, el correo | L1 y L2 | `buscar`, que usa `visibles` y contesta 404 |
| `…/comentar` | Quien puede verla | Agrega un comentario | L1 y L2 | `buscar` |
| `…/tomar` | Personal técnico | Cambia quién repara y el estado | L1 y L2 | El rol, `buscar`, y que nadie la tenga |
| `…/estado` | Quien la repara | Cambia el estado | L1 y L2 | El rol, `buscar`, que sea quien la repara y que el estado esté en la lista |
| `…/resumir` | Quien puede verla | Le pasa al agente la reparación y sus comentarios | L1 y L2 | `buscar`, con la cuenta de quien pide |
| `…/asignar` | Coordinación | Cambia quién repara, el costo y el estado | L1, L2 y L3 | El rol, y que la persona elegida sea personal técnico |
| `/exportar` | Tendría que ser coordinación | Lee todas las reparaciones, con correos y costos | Hoy, L1 y L2 | Solo que haya sesión. **Falta el rol** |

El README no nombra `/exportar` ni `/salud`. Están en `informes.py`, y en `app.py` se llega por `informes.agregar(app)`, el último renglón antes de `return app`.

Sin haber entrado se pueden pedir las cuatro de `PUBLICAS`: `entrar`, `recuperar`, `restablecer` y `salud`. `antes` manda a `/entrar` en todas las demás. Compara nombres de función, no direcciones.

**Si te faltó una:** lo más común es haber buscado solo `@app`. Las dos de `informes.py` usan `add_url_rule`, que hace lo mismo escrito de otra forma. Por eso la lista se le pide al programa.

## 4. El diagrama

![Diagrama con tres límites. Afuera, E1 Quien no entró, E2 Cliente, E3 Personal técnico y E4 Coordinación. L1, Programa del taller, encierra todo lo demás: P1 Entrada, D1 Base, D2 Registro y D3 Mensajes, y L2. L2, Solo quien entró, encierra P2 Reparaciones, P4 Agente y L3. L3, Solo coordinación, encierra P3 Oficina. Los flujos F1 a F22 están en la tabla.](img/taller.svg)

Una línea con dos puntas son dos flujos, uno en cada sentido.

| Flujos | Entre | Datos |
| --- | --- | --- |
| F1, F2 | E1 y P1 | Nombre, contraseña, token del enlace, contraseña nueva; avisos y cookie de sesión |
| F3 a F8 | E2, E3, E4 y P2 | Cookie, títulos, detalles, comentarios, estados; las reparaciones que cada quien puede ver |
| F9, F10 | E4 y P3 | Cookie, quién repara, costo; listado completo |
| F11, F12 | P2 y P4 | Una reparación y sus comentarios; el resumen |
| F13 a F18 | D1 y P1, P2, P3 | Cuentas, sesiones y enlaces; reparaciones y comentarios |
| F19, F20, F21 | P1, P2, P3 a D2 | Quién pidió, quién lo hizo, ruta, número y respuesta |
| F22 | P1 a D3 | Correo y enlace para cambiar la contraseña |

- **P1 Entrada** junta las rutas que no piden sesión, también `/salud`. **P2 Reparaciones**, las que piden haber entrado. **P3 Oficina**, `asignar` y `exportar`.
- **El dibujo muestra dónde tendría que estar `/exportar`.** En el código está afuera de L3: cualquiera que entró la usa. Si lo dibujaste así, con una nota, está mejor que este.
- **El agente** está adentro de L2 y no toca la base. Los comentarios que lee los escribió otra persona.
- **Preguntas abiertas:** ¿quién puede leer el archivo de mensajes, que tiene enlaces vigentes? ¿Quién puede cambiar o borrar el registro? ¿Cuánto tiempo se guarda? El código no lo dice.

Vale agrupar distinto. P2 junta rutas que piden solo haber entrado con otras que piden además un rol, para que el dibujo sea chico. Si las separaste por rol, el tuyo es más preciso.

## 5. Quince requisitos

`rutas.py` contesta «Completo» con estos:

1. Quien no entró no puede ver la lista ni una reparación, y se nota porque la respuesta es un 302 a /entrar.
2. Una clienta no puede ver la reparación de otra persona, y se nota porque la lista no la trae y su dirección da 404.
3. Quien es cliente o repara no puede bajar el listado completo, y se nota porque recibe un 403 y ningún correo.
4. Una clienta no puede fijar el costo de la reparación que carga, y se nota porque queda sin definir aunque mande ese campo.
5. Una clienta no puede comentar en la reparación de otra persona, y se nota porque recibe un 404 y no hay un comentario nuevo.
6. Quien repara no puede quedarse con una reparación que ya tomó otra persona, y se nota porque recibe un 404 y el nombre no cambia.
7. Quien repara no puede cambiar el estado de una reparación que no tomó, y se nota porque recibe un 403 y el estado sigue igual.
8. Quien no coordina no puede asignar ni poner un costo, y se nota porque recibe un 403 y la fila no cambia.
9. Quien coordina no puede negar que asignó una reparación, y se nota porque el registro tiene su nombre, la ruta y el número.
10. El agente no puede resumir una reparación que no puede ver quien se lo pide, y se nota porque la respuesta es un 404.
11. Quien no entró no puede probar contraseñas sin límite sobre una cuenta, y se nota porque el sexto intento en un minuto da 429.
12. Quien no entró no puede averiguar si una cuenta existe, y se nota porque la página contesta lo mismo en los dos casos.
13. Quien no entró no puede usar dos veces el mismo enlace, y se nota porque la segunda vez da 404.
14. Quien copió la cookie de una sesión no puede usarla después de que esa persona salió, y se nota porque recibe un 302 a /entrar.
15. Quien no entró no puede ver datos de personas ni de reparaciones, y se nota porque la respuesta solo dice que la base responde.

Quién **sí** puede sale de la segunda columna de la tabla de rutas.

Los que más se olvidan son el 4, por campo; el 9, de *Repudiation*, porque quien coordina sí puede asignar; y el 10, porque el agente no figura como persona.

**Resultados que no sirven:** «no le aparece el botón», «la página anda bien», «da error» sin decir cuál. Faltando la regla, los dos primeros se verían igual.

**Lo que «Completo» no demuestra:** que los requisitos sean buenos, que alcancen ni que la aplicación los cumpla.

## 6. Los tres primeros y la falla

Un orden que se sostiene: **3, 2 y 11**. El 3, porque con un pedido y una cuenta cualquiera salen todos los correos. El 2, porque es el mismo daño por el camino más usado: alcanza con cambiar un número. El 11, porque quien adivina una contraseña hace todo lo que puede esa cuenta. Vale empezar por el 11, con el argumento de que los demás dependen de él.

**El 2 se cumple.** `ana GET /reparaciones/2` da 404, igual que la 99, que no existe.

**El 3 no se cumple.** Ana recibe 200 y las tres reparaciones, con los correos y los costos de Beto. **La causa:** `antes` comprueba solo que haya sesión, y `exportar` no pide ningún rol. Nadie escribió la regla, y como la ruta no estaba en el README, nadie la echó de menos.

**El arreglo**, en `informes.py`:

```python
from apoyo import conectar, exigir_rol


def exportar():
    exigir_rol("coordinacion")
    filas = conectar().execute(
```

Va en el servidor y antes de leer nada. Sacar un enlace o cambiarle el nombre a la ruta no la cierra.

| | Antes | Después |
| --- | --- | --- |
| `ana`, `tere` | 200, con todos los datos | 403, sin datos |
| `cora` | 200 | 200 |
| `nadie` | 302 → `/entrar` | 302 → `/entrar` |

Hace falta probar con `cora` porque una ruta que rechaza a todo el mundo también le daría 403 a Ana, y dejaría a coordinación sin su listado.

**La prueba de mañana.** Con `/pendientes`, el script avisa `sin requisito: /pendientes`. Detecta que alguien sumó una ruta y nadie escribió su requisito. No detecta que una ruta con requisito no lo cumpla, ni que una ruta conocida empiece a hacer algo más.

**Un riesgo que se puede aceptar.** Alguien podría escribir cinco veces mal la contraseña de Ana y hacerla esperar un minuto, una y otra vez. Le pasa a Ana, que no puede entrar mientras tanto. No se resuelve ahora porque la espera corta los intentos de adivinar la contraseña, dura poco y la usan pocas personas. Se revisa si alguien se queja de no poder entrar o si el sitio se abre a más gente.

No conviene aceptar lo de `/exportar`: el daño no se deshace y el arreglo son dos renglones.

**Si algo no te dio igual:**

- **`NameError: name 'exigir_rol' is not defined`**, o un 500: falta sumarlo al `import`.
- **`cora` recibe 403:** el rol va sin tilde, `coordinacion`, como en `base.sql`.
- **Ana sigue recibiendo 200:** mirá que hayas guardado el archivo y que el renglón esté adentro de `exportar`, no de `salud`.

## 7. Los telescopios

1. **Sirve.** Faltando la regla, vería el préstamo en lugar del 404. Si notaste que `/prestamos/atrasados` muestra parte de ese dato por otro camino, lo viste bien: el 1 sirve para su ruta, y para la otra hay que escribir otro, que está más abajo.
2. **Se reescribe.** El botón puede faltar y la ruta aceptar igual el pedido. «…y se nota porque recibe un 403 y el préstamo sigue pendiente». El código exige el rol, así que tendría que cumplirse.
3. **Se reescribe.** «Romper» no es una acción y «anda bien» no distingue nada. Una versión: «Quien no entró no puede ver quién tiene cada telescopio, y se nota porque la lista trae solo marca y modelo».
4. **Sirve.** Mira la respuesta y también el dato.
5. **Sirve.** Dice qué renglón buscar.

**Sin un requisito que sirva:** `/prestamos/atrasados`, que no tiene ninguno, y `/telescopios`, hasta reescribir el 3.

**El que falta:** «Una socia no puede ver el teléfono de quien se atrasó, y se nota porque `/prestamos/atrasados` le contesta 403 y ningún dato». **No se cumple:** el programa pide solo haber entrado, y la función muestra nombre y teléfono de cada persona atrasada.

**Cuál primero:** ese. Alcanza con una cuenta cualquiera y un pedido, les toca a varias personas y un teléfono visto no se vuelve a esconder.

**El que no se puede saber:** el 5. Nada de lo que hay acá menciona un registro. Falta leer la función `devolver` completa y lo que corre después de cada pedido.

El error más tentador es dar por bueno el 2: tiene la forma completa y nombra bien a la persona, la acción y el dato. Lo que falla es el resultado.
