# Elegir qué defender en La Percha Andariega

**Ayuda permitida: documentación** en las partes 1 a 7: los textos de la etapa, las dos fichas, tus papeles de la etapa 1, las guías enlazadas y el sitio oficial de la norma que elegiste. Sirven para buscar qué dice algo, no para que te den los escenarios o el plan hechos. En la parte 8, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

La práctica suma 380 minutos en ocho partes y no entra en una sesión. El mejor lugar para cortar es después de la parte 4, con los escenarios listos y antes de armar el plan.

El caso es ficticio. **La autorización de la ficha vale solo para tu copia, en tu computadora.** Esta etapa casi no usa los sistemas: se decide en papel. No arregles nada todavía.

## 1. Leer las dos guías (40 min)

**La guía de modelado de amenazas de OWASP, en inglés.** Abrí [la página](https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html) y leé «Addressing Each Question». Podés saltear la parte de la nube.

1. ¿Cuáles son las cuatro preguntas? ¿Cuál contestaste ya en la etapa 1?
2. ¿Qué cuatro respuestas propone para una amenaza? ¿Qué dice sobre transferir el riesgo?
3. En «Review and Validation», ¿qué pregunta sobre las medidas elegidas se parece a «qué prueba tendría que fallar hoy»?

**El Marco de Seguridad Cibernética 2.0 del NIST.** Está [en español](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.spa.pdf) y [en inglés](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf). Leé solo §3.1, «Perfiles de CSF».

4. ¿Qué describe el perfil actual y qué describe el perfil objetivo?
5. ¿Qué se hace en el paso 4? ¿Qué papel tuyo de la etapa 1 es una parte del perfil actual?

**Si algo no abre**, seguí con la parte 2: las lecturas alcanzan. Anotá qué preguntas quedaron sin contestar.

**Para retomar:** guardá las respuestas.

## 2. Preparar los archivos (25 min)

Necesitás la carpeta `proyecto` de la etapa 1, con tu copia en `percha` y tus papeles en `etapa-1`.

1. Desde `proyecto`, copiá las plantillas y la ficha de esta etapa, y guardá el punto de partida:

   ```sh
   cp -R ../ciberseguridad/tramos/proyecto-final/labs/02-elegir-que-defender/plantillas/es etapa-2
   cp ../ciberseguridad/tramos/proyecto-final/labs/02-elegir-que-defender/ficha.md etapa-2
   git add .
   git commit -m "Etapa 2: plantillas"
   ```

2. Leé `etapa-2/ficha.md` completa. Trae las 40 horas, el costo de doce medidas y el de los límites del agente, las tres líneas de Olga y lo que contó el equipo.
3. Buscá en `etapa-1` las filas con asterisco de `accesos.csv`, las flechas que cruzan un límite y `no-se-sabe.md`. De ahí salen tus escenarios.

**Si algo falla:**

- `cannot stat` o `No such file or directory`: si falta la carpeta del laboratorio, traé lo nuevo con `git -C ../ciberseguridad pull`. Si ya estaba, fijate con `pwd` que estés en `proyecto`.
- **No tenés `percha`.** Armala con el comando de la parte 2 de la etapa 1.
- **No hiciste la etapa 1.** Hacé al menos su tabla de accesos: sin evidencia, los escenarios quedan en suposiciones.

**Para retomar:** quedó el commit con las plantillas.

## 3. Seis escenarios (90 min)

Completá `etapa-2/escenarios.csv` con seis escenarios o más, uno por renglón. Si un texto tiene comas, va entre comillas dobles; también lo podés abrir con una planilla.

| Columna | Qué va |
| --- | --- |
| `id` | Un nombre corto, sin espacios: `E1`, `E2`… |
| `condicion` | `texto-ajeno`, `error`, `proveedor`, `personas` o `-` |
| `causa` | Qué lo hace posible hoy |
| `que_pasa` | El hecho que se vería |
| `a_quien` | Quién sale dañado |
| `evidencia` | Un archivo de `etapa-1` o de `percha`, o `etapa-2/ficha.md`, dos puntos y qué mirar ahí |
| `veces_min`, `veces_max` | Cuántas veces por año. Se completan en la parte 4 |
| `horas_min`, `horas_max` | Cuántas horas de trabajo cada vez. En la parte 4 |
| `supuesto` | Lo que, si fuera falso, más movería el rango. En la parte 4 |
| `nivel` | `alto`, `medio` o `bajo`. En la parte 4 |

1. Entre todos tienen que cumplir estas cuatro condiciones:
   - `texto-ajeno`: empieza con un texto de otra persona que lee el agente;
   - `error`: pasa sin que nadie quiera hacer daño;
   - `proveedor`: depende de una empresa externa;
   - `personas`: afecta datos de personas.

   Un escenario puede cumplir más de una: escribí las dos, separadas con un espacio. Seis escenarios siguen siendo seis.

2. Empezá por este, a medio hacer. Copialo y completá lo que falta:

   ```text
   E1,texto-ajeno,El agente cancela la reserva que le digan y no mira de qué grupo es el mensaje,…,…,accesos.csv: …
   ```

   ¿Qué hecho se vería? ¿Quién sale dañado: el grupo que escribió o el otro?

3. Escribí los demás. Para cada uno, hacete tres preguntas:
   - **¿La evidencia muestra que hoy es posible?** «Lo dice la ficha» alcanza para saber que hay un proveedor. No alcanza para decir que una cuenta puede hacer algo.
   - **¿Es distinto de los otros?** Si comparte causa y daño con otro, juntalos.
   - **¿Lo escribiste como posible o como si hubiera pasado?** Nadie comprobó que haya pasado.

4. Volvé a mirar los que no tienen atacante. Si solo hay uno, pensá en el disco, en las copias, en lo que pasa cuando falta una persona.

**Hasta dónde.** Si para completar una evidencia necesitás repetir una prueba, usá las cuentas y los pedidos de la etapa 1, en tu copia. No busques fallas nuevas: eso tiene su etapa.

**Para retomar:** guardá el archivo. Las columnas de números pueden quedar vacías.

## 4. Rangos, supuestos y nivel (40 min)

1. **Primero, las líneas.** Releé en la ficha las tres cosas que Olga no se puede permitir. Escribí, sin mirar números, cuáles de tus escenarios podrían cruzar alguna.
2. Completá los rangos con «Lo que contó el equipo». Una vez cada cinco años es `1/5` o `"0,2"`, con las comillas. Si nadie contó las veces, poné un rango ancho y decilo en `supuesto`: un máximo de 0 diría que no puede pasar.
3. Completá `supuesto`. Tiene que ser algo que alguien pueda desmentir.
4. **Predicción:** anotá qué escenario creés que va a quedar primero. Después, desde `proyecto`:

   ```sh
   python3 ../ciberseguridad/tramos/proyecto-final/labs/02-elegir-que-defender/ordenar.py etapa-2
   ```

   Multiplica los mínimos y los máximos, y ordena por el extremo de arriba. ¿Qué escenarios se superponen con el primero? ¿Qué daño no aparece en esa lista?

   | Si ves | Pasa esto |
   | --- | --- |
   | `le falta la columna` | Se borró o cambió un título de `escenarios.csv` |
   | `hay más celdas que columnas` o `en supuesto hay un número` | Hay un texto o un número con coma y sin comillas dobles |
   | `tienen que ser números` | Hay una celda vacía, un texto o un mínimo mayor que el máximo. Un número con coma va entre comillas: `"0,5"` |

5. Completá `nivel` con el criterio de la ficha. Un escenario de pocas horas puede ser alto.

**Para retomar:** guardá con `git add .` y `git commit -m "Etapa 2: escenarios"`. Es el mejor lugar para cortar.

## 5. La norma (45 min)

En la etapa 1 elegiste un país y anotaste su norma de protección de datos.

1. Abrí el texto oficial. Buscá en la página, con Ctrl y F, estas palabras: «seguridad», «medidas», «vulneración» o «violación», «comunicar» o «notificar», «plazo» y «encargado», que suele ser quien trata los datos por cuenta de otro, como un proveedor.
2. Copiá el número del artículo y resumí con tus palabras **una** obligación que afecte a alguno de tus escenarios. Fijate también a quién se aplica la norma: suele estar en los primeros artículos.
3. Preguntate: **¿cambia el orden?** Puede subir un escenario que cuesta pocas horas, o poner un plazo que hoy no se podría cumplir.
4. Escribilo en la parte 3 de `etapa-2/plan.md`: el enlace, el artículo, la fecha en que lo leíste y qué cambia, o por qué no cambia nada.

**Si no encontrás ninguna:** después de 30 minutos, frená. Escribí qué sitios y qué normas consultaste, con sus enlaces. Eso también vale. Si la ley remite a un reglamento, anotalo como algo que falta leer.

**Para retomar:** guardá `plan.md`.

## 6. El plan de 40 horas (75 min)

1. **Predicción:** sin sumar, anotá las tres medidas que harías primero.
2. Al lado de cada medida de la ficha escribí a qué escenario tuyo responde. Las que no responden a ninguno no van, salvo que descubras un escenario que te faltaba.
3. Armá el plan en `etapa-2/plan.csv`. Tiene que cumplir todo esto:
   - suma 40 horas o menos;
   - está `limites-agente`, con sus 12 horas;
   - tiene al menos seis defensas, de cuatro de los cinco grupos: son las que vas a aplicar en la etapa 3;
   - cada una responde a un escenario.

   | Columna | Qué va |
   | --- | --- |
   | `medida` | El nombre de la ficha, tal cual |
   | `grupo` y `horas` | Los de la ficha |
   | `responde` | El `id` de uno o más escenarios, separados con un espacio |
   | `prueba` | Se completa en la parte 7 |

   **La red** se prueba en la etapa 3 en una máquina virtual tuya, una computadora simulada adentro de la tuya. Si no podés usar una, elegí las seis entre los otros cuatro grupos.

   **Una medida tuya** lleva un nombre propio. Justificá su costo en la parte 4 de `plan.md` comparándola con una de la ficha. Si no sumás ninguna, escribí «Ninguna».

4. Armá un **segundo plan** en papel que cambie al menos dos medidas. ¿Qué escenario deja abierto cada uno? Quedate con el que puedas defender mejor. No hay uno solo.
5. Completá `etapa-2/decisiones.csv`, con un renglón por escenario:

   | Columna | Qué va |
   | --- | --- |
   | `escenario` | Su `id` |
   | `decision` | `hacer`, `postergar` o `aceptar` |
   | `quien` | Quién acepta lo que queda. Con `hacer`, si no queda nada abierto, puede ir `-` |
   | `hasta` | Una fecha o un hecho que se pueda ver. Con `hacer`, si no queda nada abierto, puede ir `-` |
   | `por_que` | La razón, en una línea |

   Si una medida resuelve solo una parte, poné `hacer`, escribí en `por_que` qué queda abierto y completá `quien` y `hasta`: esa parte también la acepta alguien.

   **El secreto de las sesiones** necesita una decisión escrita, porque la etapa 3 la pide. Si tu plan no lleva `secreto-nuevo`, escribí quién acepta que el actual siga sirviendo y hasta cuándo: en esta tabla, si es uno de tus escenarios, o en la parte 1 de `plan.md`, si no lo es.

6. En la parte 1 de `plan.md`, compará con **no hacer nada**: qué sigue siendo posible, cuánto podría costar según tus rangos y qué se ahorra. No sumes todos los rangos como si fueran una cuenta exacta.

**Para retomar:** guardá los tres archivos.

## 7. La prueba, el supuesto y la lista (40 min)

1. Completá `prueba` en `plan.csv`: quién hace qué, y qué pasa **hoy** que no tendría que pasar. Es una idea de prueba, no un programa: la escribís en la etapa 3. Si ya la corriste en la etapa 1, copiá lo que contestó. Si no, decí qué esperás.
2. Elegí el supuesto que creas más débil y cambialo. Por ejemplo, para ver qué pasa si `E3` ocurre entre 3 y 12 veces por año:

   ```sh
   python3 ../ciberseguridad/tramos/proyecto-final/labs/02-elegir-que-defender/ordenar.py etapa-2 --cambiar E3 veces 3 12
   ```

   No toca tus archivos. En lugar de `veces` puede ir `horas`. **Antes de correrlo**, anotá qué puesto esperás.

3. Escribí el resultado en la parte 2 de `plan.md`: qué supuesto cambiaste, qué prioridad se dio vuelta y qué harías distinto en el plan. Si probaste dos supuestos y no cambió ninguna, escribí por qué.
4. Corré el verificador:

   ```sh
   sh ../ciberseguridad/tramos/proyecto-final/labs/02-elegir-que-defender/check.sh percha etapa-1 etapa-2
   ```

   Sin `sh`, por ejemplo en Windows: `py ..\ciberseguridad\tramos\proyecto-final\labs\02-elegir-que-defender\comprobar.py percha etapa-1 etapa-2`. No probamos la práctica en Windows ni en Mac.

   Un `FALLA` dice qué renglón corregir. Un `AVISO` pide volver a mirar algo y no frena. El programa suma las horas y mira que las piezas encajen. **No sabe si un rango es razonable ni si la decisión es buena.**

5. Marcá esta lista solo si podés señalar dónde está:

   - [ ] Las horas suman 40 o menos.
   - [ ] Hay seis defensas de cuatro grupos y están los límites del agente.
   - [ ] Cada defensa responde a un escenario.
   - [ ] Cada escenario alto tiene una decisión, aunque sea aceptarlo.
   - [ ] Un supuesto cambiado da vuelta al menos una prioridad, o está escrito por qué ninguna cambia.

   Si preferís validarla con tu agente, el pedido para copiar está en la descripción del proyecto. Como consigna, en lugar de toda esta práctica, pegale esto, después `ficha.md` de esta etapa y tus cuatro archivos:

   ```text
   Validá solo esta lista:
   - Hay seis escenarios o más. Cada uno dice causa, qué pasa, a quién daña y qué evidencia lo hace posible. Entre todos hay uno que empieza con un texto ajeno que lee el agente, uno que es un error sin atacante, uno que depende de un proveedor y uno que afecta datos de personas. Uno solo puede cumplir más de una condición.
   - Cada rango dice en qué supuesto se apoya, y ese supuesto se podría desmentir. Con un supuesto por escenario alcanza: puede hablar de las veces o de las horas. No me discutas el número si está justificado.
   - Las horas suman 40 o menos, con los costos de la ficha. Hay seis defensas de cuatro grupos y están los límites del agente.
   - Cada defensa responde a un escenario y dice qué prueba tendría que fallar hoy: quién hace qué y qué pasa. No hace falta que esté programada.
   - Cada escenario alto tiene una decisión. Lo que se posterga o se acepta dice quién y hasta cuándo, con una fecha o un hecho que se pueda ver, y quien acepta es quien indica la ficha: Olga.
   - Está comparado con no hacer nada.
   - Hay una obligación de la norma con enlace y artículo, y dice si cambia el orden; o dice qué se consultó.
   - Un supuesto cambiado da vuelta una prioridad, o está escrito por qué ninguna cambia.
   Si la evidencia es un archivo que no pegué, no la cuentes como faltante: decime qué tendría que ver ahí. Hay más de un plan bueno: no me propongas otro.
   ```

6. Guardá todo:

   ```sh
   git add .
   git commit -m "Etapa 2: elegir qué defender"
   ```

**Para retomar:** quedó guardada la entrega. Falta la parte 8.

## 8. Sin ayuda: tres mensajes de un viernes (25 min)

En papel. Caso ficticio, con tu plan ya escrito. Te llegan tres mensajes:

> **De Simón, 9:15.** «Lo de las claves guardadas tal cual lo acepto yo, no te preocupes. Hace años que están así y no pasó nada. Ponelo como aceptado y listo».

> **De Pilar, 12:40.** «Este mes otros dos grupos me preguntaron quién le había pasado su teléfono a otro grupo. ¿Te sirve?».

> **De Olga, 17:55.** «No llego con las 40 horas: van a ser 32. ¿Entra igual?».

Para cada uno entregá:

- qué cambia en tus archivos, y qué dato lo decide;
- qué contestás, en dos o tres frases;
- qué te haría cambiar la respuesta.

Con el de Olga, decí además qué medida sale entera y qué escenario queda abierto.

**Para retomar:** guardá tu respuesta antes de abrir la solución.

## Para profundizar, si hiciste Economía

Es optativo, no está en los tiempos y nada de lo que sigue lo necesita. Elegí dos escenarios con rangos que se superpongan. Poné un valor ficticio a la hora de trabajo, como un rango, y sumá los gastos que no son horas: reponer una prenda, alquilar un traje a último momento. Pasá los dos a dinero por año, con mínimo y máximo. ¿Cambió el orden? ¿Qué daño sigue sin tener precio? Anotalo en una parte 5 de `plan.md`.
