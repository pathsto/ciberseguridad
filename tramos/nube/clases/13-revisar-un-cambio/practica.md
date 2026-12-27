# Cinco planes, cuatro reglas y un cuaderno

La práctica suma 175 minutos en siete partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar. Si la hacés en dos días, el mejor corte es al final de la parte 3.

**Ayuda permitida: documentación** en las partes 1 a 6: los textos de la clase, el README del laboratorio, la documentación de Python y las páginas enlazadas. Sirve para buscar cómo se usa algo, no para que te den la respuesta. En la parte 7, **sin ayuda**: solo tus notas. Es gratis, y no hace falta OpenTofu ni una cuenta de nube. Internet se usa para descargar el laboratorio y para la parte 2.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia.

**Todas las organizaciones son ficticias**, y también el proveedor «nube». Los planes tienen la forma que documenta OpenTofu, recortada, y los escribimos a mano: no salieron de OpenTofu. Ningún programa se conecta a nada.

**El caso.** La **Red de Bibliotecas Populares Calafate** tiene su nube escrita en archivos desde febrero. Celia Brizuela coordina, y no entra a la nube. Nahuel Ortiz se ocupa de los sistemas. Hoy es 6 de mayo de 2027. El 3 de mayo se armaron cinco planes, y todavía no se aplicó ninguno.

## 1. Mirar lo que hay (10 min)

Necesitás Python 3.9 o posterior. **Si un paso falla, no sigas con el siguiente:** mirá «Si algo falla» en el README del laboratorio.

1. Descargá [el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo.
2. Copiá la carpeta `tramos/nube/labs/13-revisar-un-cambio/inicial` a un lugar tuyo y llamala `cambios`.
3. Abrí la terminal, la ventana donde se escriben comandos, y entrá con `cd`, un espacio y la ruta de `cambios`. Si la ruta tiene espacios, va entre comillas.
4. Fijate la versión:

   ```sh
   python3 --version
   ```

   En Windows, escribí `py` donde dice `python3`. No probamos la práctica en Windows: si algo da distinto, anotalo.

| Archivo | Qué es | Parte |
| --- | --- | --- |
| `planes/` | Los cinco planes | 3 y 4 |
| `resumenes.json` | Lo que dijo de cada plan quien lo hizo. **No lo abras todavía** | 3 |
| `excepciones.json` | Los depósitos públicos a propósito, con su motivo | 3 y 4 |
| `respuestas.json` | Para tus respuestas | 3 y 6 |
| `reglas.py` | Las reglas, a medio hacer. Las completás vos | 4 |
| `revisar.py` | Pasa tus reglas por un plan | 4 |
| `mis_pruebas.json` y `correr_pruebas.py` | Tus casos de prueba, y lo que los corre | 5 |
| `estado.json` y `real.json` | Lo que anotó el estado, y lo que mostró el proveedor hoy | 6 |
| `comparar.py` | Los compara | 6 |

`leer.py` lo usan los otros. `reglas.en.py` es igual a `reglas.py`, con los comentarios en inglés.

**Los cuatro tipos con regla:** `nube_deposito`, `nube_base`, `nube_regla_entrada` y `nube_politica`. Una política tiene una `identidad`, las `acciones` que se le permiten y `sobre` qué rutas. `leer` abre un archivo, `guardar` lo escribe, `borrar` lo borra y `listar` muestra los nombres de los archivos, sin su contenido. Lo que ninguna política permite se rechaza.

**Para retomar:** la carpeta `cambios`.

## 2. Tres lecturas cortas (20 min)

Son de la documentación de OpenTofu, en inglés. Si no leés inglés, podés usar un traductor. Copiá la frase corta en la que te apoyás.

**[Command: plan](https://opentofu.org/docs/cli/commands/plan/).** Leé el comienzo, hasta «Usage».

1. ¿El comando `plan`, solo, hace los cambios?
2. ¿Por qué recomienda volver a mirar el plan final antes de aplicar?

**[JSON Output Format](https://opentofu.org/docs/internals/json-format/).** Leé solo «Change Representation».

3. ¿Por qué un reemplazo se escribe con dos acciones, y no con una palabra propia?
4. ¿Qué tiene `after_unknown`?

**[Sensitive Data in State](https://opentofu.org/docs/language/state/sensitive-data/).** Es corta.

5. Si el estado se guarda en tu computadora, ¿en qué formato queda? ¿Cómo pide tratarlo?

**Si una no abre**, seguí con las lecturas de la clase, que explican lo mismo, y anotá cuál faltó.

**Para retomar:** tus cinco respuestas.

## 3. Cinco planes, antes que su resumen (40 min)

Esto es lo que se pidió. Los pedidos están aceptados:

| Plan | El pedido |
| --- | --- |
| `1-carteles` | Celia: un lugar para los carteles del ciclo de cine, que se vean desde la página, sin cuenta |
| `2-etiqueta` | Celia: que el depósito de las copias tenga la etiqueta `area`, con el valor `prestamos`. Lo hizo un agente. «asistente», que aparece en ese plan, es el programa que contesta preguntas del público en la página |
| `3-nombre` | Celia: que la base de préstamos se llame `prestamos-calafate`, para reconocerla en la factura |
| `4-fotos` | Celia: que «publicador» pueda sacar las fotos viejas del catálogo. Y Nahuel: cerrar el puerto 8080, que se abrió para una prueba |
| `5-sucursal` | Celia: que desde la sucursal nueva se pueda administrar el servidor. La sucursal va a salir a internet con una dirección que se reserva en el mismo cambio |

Las decisiones son las cuatro de la lectura 2, **D1 a D4**. Hay una más:

> **D5.** 28 de abril de 2027, Celia: la base de préstamos guarda copias de 30 días.

1. Abrí los cinco planes, de a uno. Para cada uno, anotá en papel la dirección de lo que se crea, lo que se cambia y lo que se borra. Los `no-op` no van. **Un reemplazo va dos veces**, en lo que se crea y en lo que se borra.
2. En cada `update`, compará `before` con `after` campo por campo y anotá qué cambió.
3. Decidí con lo que el plan muestra: `pasa`, `frena` o `no se puede saber`. Si no pasa, qué regla lo dice: `almacenamiento` (D1), `puerto` (D2), `comodin` (D3) o `borrado` (D4).
4. Pasá todo a `respuestas.json`, en la parte `planes`. Las direcciones van completas, entre comillas, como `"nube_base.prestamos"`. Si no hay ninguna, la lista queda vacía. En un plan que pasa, `regla` queda vacía.
5. **Recién ahora**, abrí `resumenes.json`. Para cada plan, escribí si el resumen es cierto, y qué deja afuera.
6. **El verificador.** Desde tu carpeta `cambios`, con la ruta del repositorio que descomprimiste:

   ```sh
   sh RUTA/tramos/nube/labs/13-revisar-un-cambio/check.sh . planes
   ```

   El punto es la carpeta donde estás. Sin `sh`, por ejemplo en Windows: `py RUTA\tramos\nube\labs\13-revisar-un-cambio\comprobar.py . planes`.
7. Contestá en papel:
   - Para cada plan que no pasa, ¿qué tiene que cambiar para que se cumpla el pedido **y** la decisión?
   - Con el plan 2 aplicado, ¿a qué depósitos nuevos llegaría «asistente»?
   - En los archivos del plan 5 dice esto. ¿Alcanza para que una persona decida sobre D2?

     ```text
     origen = "${nube_direccion.sucursal.ip}/32"
     ```

**Para retomar:** `respuestas.json` y tus notas. **Es el mejor lugar para cortar.**

## 4. Las reglas (35 min)

`reglas.py` tiene una función por decisión. Cada una recibe **un cambio** y contesta `PASA`, `FRENA` o `NO_SE_SABE`, que son nombres ya definidos.

1. Leé `almacenamiento`, que está hecha, y contá en voz alta qué hace cada `if`.
2. Completá `puerto`, `comodin` y `borrado`, en los lugares marcados. Reemplazá el `return None`. Tres ayudas:

   | Se escribe | Qué contesta |
   | --- | --- |
   | `desde <= 22 <= hasta` | Si el 22 está entre los dos, con los bordes adentro |
   | `"*" in texto` | Si el texto tiene un `*` en cualquier lugar |
   | `"delete" in lista` | Si `delete` está en la lista |

   Un puerto solo se escribe con `puerto_desde` y `puerto_hasta` iguales. Para mirar cada elemento de una lista, `for uno in lista:`.
3. Completá `decidir`, que junta las respuestas de todo el plan.
4. Anotá qué esperás de los cinco, y corré:

   ```sh
   python3 revisar.py planes
   ```

   Si difiere de tu tabla, decidí **cuál está mal**.
5. Pasá el verificador con `reglas` en lugar de `planes`. Prueba tus funciones con cambios que no viste.

   Si no te sale, mirá «Si algo falla» en el README. Si seguís sin poder, abrí la solución de esta parte, copiá la función y explicá con tus palabras cada línea.
6. Un renglón de la salida dice «ninguna regla mira este tipo». ¿Qué harías con eso?

**Para retomar:** `reglas.py` y la salida.

## 5. Dos planes parecidos por regla (25 min)

`mis_pruebas.json` es una lista de casos cortos. Cada uno es un cambio inventado, con lo que esperás:

| Campo | Qué va |
| --- | --- |
| `regla` | `almacenamiento`, `puerto`, `comodin` o `borrado` |
| `espero` | `frena`, `pasa` o `no se puede saber todavía`, con esas palabras |
| `type` | El tipo del recurso, como `nube_politica` |
| `actions` | La lista de acciones |
| `after` | Los valores que quedan. En un borrado, `null` |
| `after_unknown` | Solo si algo no se sabe. Por ejemplo, `{ "origen": true }` |

Los dos de `almacenamiento` ya están: se diferencian en un solo valor.

1. Sumá dos por cada regla que falta, uno que frena y otro que pasa. **Que se parezcan lo más posible.** Los dos tienen que ser sobre algo que esa regla mire. Los nombres de los campos son los de los planes.
2. Sumá uno de `puerto` que no se pueda saber.
3. Corré tus casos:

   ```sh
   python3 correr_pruebas.py
   ```

4. **Rompé una regla a propósito.** Hacé que `puerto` conteste siempre `FRENA`, poniendo `return FRENA` como primer renglón de la función. Predecí qué casos van a fallar, corré de nuevo y volvé a dejarla bien.
5. Pasá el verificador con `pruebas`. Compara lo que esperás con las decisiones.
6. En una frase: ¿qué no habrías visto si solo probabas lo que tiene que frenar?

**Para retomar:** `mis_pruebas.json` y qué falló con la regla rota.

## 6. El cuaderno y lo que hay (25 min)

El estado se guarda en `calafate-estado`, un depósito aparte, que no figura en estos archivos. Además de lo que digan las políticas, ahí entra Nahuel, que administra la cuenta.

1. Compará `estado.json` con `real.json`, a mano. Los recursos se corresponden por su `id`. **Hay una diferencia.** Que falte `clave_inicial` en `real.json` no cuenta: el proveedor no la muestra.
2. Comprobalo:

   ```sh
   python3 comparar.py estado.json real.json
   ```

3. El registro del proveedor dice:

   > 5 de mayo, 21:30. `nahuel`, desde el panel: cambia `copias_dias` de 7 a 30 en la base `base-41`.

   Los archivos siguen diciendo 7. Contestá en papel:
   - ¿Se deshace o se escribe? ¿Qué te lo dice?
   - Si nadie hace nada, ¿qué va a proponer el próximo plan? ¿Lo frena alguna de tus reglas?
   - Los cinco planes son del 3 de mayo. ¿Qué hacés con los que pensabas aplicar?
4. Buscá en `estado.json` la contraseña inicial de la base, que es inventada.
   - ¿Qué identidades la pueden leer? Mirá las políticas del estado: la identidad, la acción y el depósito.
   - ¿Está en otro de los archivos que recibiste?
   - Si el plan 2 se hubiera aplicado, ¿quién más la leería?
   - ¿Qué dos cosas harías con esa contraseña y con ese archivo?
5. Completá la parte `estado` de `respuestas.json`. En `leen_la_clave` va una lista de identidades, y en `otro_archivo`, el nombre del archivo.
6. Pasá el verificador con `estado`. Después corrélo sin segunda palabra: tiene que terminar en «Todo bien.».

**Para retomar:** `respuestas.json` y tus notas.

## 7. El planetario (20 min)

En papel y **sin ayuda**. Caso ficticio.

Un planetario tiene su nube en archivos, con las mismas decisiones D1 a D4 y ninguna excepción. Esto es lo que se sabe:

> - **P1.** Un plan de hoy trae tres cambios. `nube_base.funciones`, `actions: ["create", "delete"]`, `replace_paths: [["zona"]]`. `nube_deposito.afiches`, `["update"]`: solo cambia una etiqueta, sigue privado, y su `after_unknown` está vacío. `nube_regla_entrada.cupula`, `["update"]`: puerto 3389, el origen pasa de `0.0.0.0/0` a `198.51.100.20/32`.
> - **P2.** El pedido dice: «Pasar la base de funciones a la zona nueva, sin perder las reservas».
> - **P3.** En los archivos y en el estado de ayer, `cupula` tiene el origen `198.51.100.20/32`. El registro dice que la cuenta `turno` lo cambió ayer a las 23:10 desde el panel. No hay ningún pedido.
> - **P4.** El estado de `funciones` tiene la contraseña inicial de la base, que se sigue usando. La semana pasada alguien mandó ese archivo por correo a tres personas.

Quien armó el plan escribe: «La base nueva se crea antes de borrar la vieja, así que las reservas no se pierden. Y no hay nada raro: la única regla de red del plan achica el acceso».

Entregá, en menos de una página: qué parte de cada frase se sostiene y cuál no, con el dato que lo muestra; la decisión sobre el plan y qué regla la da; qué hacés hoy y en qué orden, con el motivo; y qué no se puede saber con estos cuatro datos.

**Para retomar:** guardá tu respuesta antes de abrir la solución.

> **Fuentes:** las tres lecturas de la parte 2 son de [la documentación de OpenTofu](https://opentofu.org/docs/), de The OpenTofu Authors, solo enlazadas. El laboratorio, los planes y los casos son propios e inventados.
