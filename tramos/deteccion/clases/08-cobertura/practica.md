# De seis reglas a cincuenta y cinco filas

La práctica suma 180 minutos en seis partes. Podés cortar al terminar cualquiera: «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 3.

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, el README del laboratorio, los manuales y las páginas enlazadas. Sirve para buscar cómo se usa algo, no para que te den el resultado. En la parte 6, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia.

Necesitás Python 3.9 o posterior, en Linux, macOS o Windows. No se instala nada más. Si no podés correrlo, hacé las partes 1, 2, 5 y 6 con las salidas guardadas del final, escribí en papel la consulta de la parte 3 y, en la 4, predecí y compará con la solución. Al lado de cada resultado anotá «leído», no «ejecutado».

Todos los datos son inventados. Los programas leen una base local: ninguno usa la red ni mira tu computadora, y ninguno prueba una técnica contra nada.

**Si algo falla, no sigas con el paso siguiente.** Anotá el comando y el mensaje, y mirá «Si algo falla» en el README.

## 1. Lo que dice el informe (25 min)

**Caso ficticio.** La Biblioteca Rodante Amancay presta libros en una sede y en tres bibliobuses. Irene Paz y Rocío Vera trabajan en la oficina, y Tomás Luna mantiene los servidores. En los mostradores se usa una cuenta compartida, `mostrador`. El servicio `copias` guarda copias de los servidores, y `asistente-catalogo` es un agente de IA que ordena fichas a pedido de Irene. Es el 10 de diciembre de 2026. El último informe dice: «Tenemos 6 reglas para 10 hipótesis: 60 % de cobertura».

1. Leé en inglés [Measuring Detection Coverage](https://center-for-threat-informed-defense.github.io/summiting-the-pyramid/detection-ttv/detectioncoverage/). Es una página. Contestá con tus palabras y copiá la frase corta en la que te apoyás:
   - ¿Qué dos cosas hay que mirar además de que exista una regla?
   - ¿Qué dice que **no** es el objetivo?
   - Esta clase cuenta equipos con datos y con pruebas. ¿Eso está en la página o lo agrega la clase?
2. Conseguí el laboratorio, si no lo tenés: `git clone --depth 1 https://github.com/pathsto/ciberseguridad`. Sin `git`, en esa misma página, **Code** y **Download ZIP**; la carpeta se llama `ciberseguridad-main`. Después:

   ```sh
   cd ciberseguridad/tramos/deteccion/labs/08-cobertura
   python3 --version
   python3 cobertura.py preparar
   ```

   `python3 --version` tiene que mostrar 3.9 o un número mayor. `preparar` crea `trabajo/`, donde vas a escribir. En Windows, el comando puede ser `py` en lugar de `python3`.
3. Mirá las tablas:

   ```sh
   python3 cobertura.py tabla hipotesis
   python3 cobertura.py tabla reglas
   python3 cobertura.py tabla alcance
   ```

   Esto guarda cada fuente en esta clase:

   | Fuente | Qué guarda |
   | --- | --- |
   | `ingresos` | Cada ingreso, cada uso de `sudo`, que corre un comando con permisos de administrador, y cada cambio de grupo de una cuenta |
   | `flujos` | Quién le habló a quién en la red, y cuánto mandó |
   | `base` | Lo que se lee y lo que se cambia en la base de datos |
   | `agente` | Lo que hace `asistente-catalogo` |

   En la clase 1, `base` guardaba solo los cambios; acá guarda también lo que se lee.

   Borrar las copias o apagar «copias» pide `sudo`: por eso H10 se busca en `ingresos`.

   `alcance` tiene una fila por cada hipótesis y equipo donde podría pasar. ¿Cuántas son? Esa es la cantidad de filas que va a tener tu tabla.
4. ¿Cuántas de las diez hipótesis tienen al menos una regla? ¿Por qué el informe no puede decir 60 %, ni siquiera contando reglas?
5. **La predicción.** De todas las filas, ¿en cuántas pensás que va a quedar `probada`? Escribí un número y por qué.

**Para retomar:** guardá tus respuestas de los puntos 1, 4 y 5.

## 2. Quince filas a mano (35 min)

Todavía no escribas la consulta.

1. Mirá qué registros llegaron el 9 de diciembre, el día que se revisa:

   ```sh
   python3 cobertura.py consulta senales.sql
   ```

   `consulta` corre el archivo que le pases. `filas` cuenta las señales que llegaron, y `horas`, de cuántas horas distintas son. Hay un equipo en el que no coinciden. ¿Qué pasó? ¿Qué equipos no aparecen en `ingresos`, y cómo lo supiste?
2. Mirá las pruebas:

   ```sh
   python3 cobertura.py tabla pruebas
   ```

   `esperado` es lo que tenía que hacer la regla y `salio`, lo que hizo. Si `forma` está en NULL, se probó un caso permitido que se parece al que se busca.
3. Abrí `trabajo/a-mano.csv` con un editor de texto. Tiene quince filas: las de H01, H06 y H08. Completá la columna `estado` con uno de estos cuatro, así escritos:

   ```text
   sin dato
   con dato y sin regla
   con regla sin probar
   probada
   ```

   Al lado de cada fila, en tus notas, poné qué te hizo decidir: la hora que falta o el número de la prueba.
4. Marcá las dos filas en las que menos confiás y comprobá:

   ```sh
   python3 revisar.py mano
   ```

   Dice qué filas mirar, no qué estado va.
5. Para H01, anotá las dos cuentas: en cuántos equipos de su alcance está probada y cuántas de sus formas vio la regla en una prueba. Las formas están en `python3 cobertura.py tabla formas`. Predecí con cuáles avisa R1 y corré la regla sobre un ensayo de cada una:

   ```sh
   python3 cobertura.py ensayar
   ```

   La regla está en `R1.sql` y los ensayos son filas inventadas de la tabla `ensayo`. Mirala con `python3 cobertura.py tabla ensayo`: ¿por qué R1 no puede ver las otras dos formas? ¿Es el mismo motivo?

**Para retomar:** guardá `trabajo/` y tus dos cuentas de H01.

## 3. La consulta que arma la tabla (45 min)

Escribila en `trabajo/cobertura.sql`. Tiene que devolver tres columnas, en este orden: `hipotesis`, `equipo` y `estado`, con una fila por cada fila de `alcance`. Ningún estado se escribe a mano para un equipo o una hipótesis en particular: sale de las tablas.

Andá por pasos y corré cada uno con `python3 cobertura.py consulta trabajo/cobertura.sql`:

1. **Las filas.** Uní `alcance` con `hipotesis` para saber qué fuente necesita cada fila. Contá: ¿son las que anotaste en la parte 1?
2. **El dato.** Con `WITH`, armá una lista de las fuentes y equipos que tienen señal en 24 horas distintas del período. El período sale de la tabla `periodo`. `HAVING`, que elige grupos ya armados, sirve para quedarte con los completos. Después, el primer `WHEN`.
3. **La regla.** El segundo `WHEN`: ¿hay alguna regla para esa hipótesis?
4. **La prueba.** El tercero. Tienen que coincidir la regla, la versión que corre hoy y el equipo; se esperaba un aviso y lo hubo.
5. Compará con tus quince filas. Si algo no coincide, buscá quién se equivocó: puede ser la consulta o puede haber sido tu tabla.

Si te trabás más de diez minutos en un paso, volvé a la consulta de la tercera lectura y cambiá una pieza por vez.

Antes de comprobar, anotá qué parte de tu consulta creés que puede fallar con otros datos:

```sh
python3 revisar.py consulta
```

No mira cómo está escrita. Compara tu tabla con otra que arma sin SQL: con estos datos, sin los registros de cada equipo y con doce juegos de datos al azar. Si falla con los datos al azar, los deja en `trabajo/otra.db`.

**Para retomar:** guardá `trabajo/cobertura.sql`. Este es un buen lugar para cortar.

## 4. Sacar un equipo (20 min)

1. **Predecí**, sin correr nada: si `archivos` deja de mandar todos sus registros, ¿qué filas cambian, de qué estado a cuál, y cuántas quedan en `probada`?
2. Comprobalo. `quitar` trabaja sobre una copia:

   ```sh
   python3 cobertura.py quitar archivos
   ```

   ¿Qué diría el informe del 60 % después de este cambio?
3. Ahora predecí lo mismo con `movil-3` y corré `quitar movil-3`. Explicá el resultado: ¿es la misma falla que tiene una tabla que cuenta reglas?
4. Mirá el resumen, que usa tu consulta:

   ```sh
   python3 cobertura.py resumen
   ```

   La primera tabla cuenta estados. La segunda dice, para cada forma, en cuántos equipos `probada` hubo una prueba con aviso. Compará con tu predicción de la parte 1.
5. Mirá H02 en las dos tablas. ¿Qué esconde la primera que muestra la segunda?
6. Escribí el reemplazo de «60 % de cobertura» en tres oraciones como mucho. Tiene que decir cuántas filas están probadas y de cuántas, algo sobre las formas y algo que la tabla **no** dice.

**Para retomar:** guardá tu reemplazo.

## 5. Diez horas (30 min)

Hay diez horas de trabajo hasta fin de mes. Tomás estimó siete trabajos, y cada uno cierra o achica un hueco:

| Trabajo | Horas | Qué es |
| --- | --- | --- |
| T1 | 3 | Probar R1 en `puesto-2`, `puesto-3` y `movil-1` |
| T2 | 4 | Que `movil-3` mande sus ingresos |
| T3 | 5 | Escribir una regla para H07 y probarla en `catalogo` |
| T4 | 5 | Que `respaldo` mande lo que se lee y se cambia en su base |
| T5 | 7 | Escribir una regla para H09 y probarla donde actúa el agente y llegan sus registros |
| T6 | 4 | Escribir una regla para H10 y probarla en los tres servidores |
| T7 | 6 | Escribir una regla para H01 «a-la-primera» y probarla en los cuatro equipos donde R1 está probada |

`respaldo` guarda una copia de la base de lectores: nombres, direcciones y qué leyó cada persona.

1. Para cada trabajo, anotá qué daño habría si eso pasa y nadie lo ve, y si la biblioteca se enteraría de otra manera. Es un caso inventado: donde falte un dato, escribí qué suponés.
2. **Elegí dos** que sumen diez horas o menos, antes de simular nada. Los otros cinco se aceptan.
3. Completá `trabajo/decision.csv`. En `decision` va `cerrar` o `aceptar`. En `motivo`, una oración; si lleva comas, ponela entre comillas dobles. En `revisar`, el día en que se vuelve a mirar cada hueco aceptado, así: `2027-02-15`.
4. Comprobá la forma. El programa cuenta horas y fechas; no juzga tus motivos:

   ```sh
   python3 revisar.py decision
   ```

5. **Predecí** cuántas filas `probada` suma tu elección. Después simulala, con tus dos trabajos en lugar de estos:

   ```sh
   python3 cobertura.py simular T1 T6
   ```

   Muestra cómo quedaría **si todo sale bien**. No prueba que las reglas nuevas funcionen.
6. Simulá también T7 solo. ¿Por qué cambia tan poco la primera tabla, y qué cambió de verdad?
7. Leé tus cinco huecos aceptados como si fueras Rocío y no hubieras estado en la decisión. ¿Cada motivo se puede discutir? Corregí el peor.

**Para retomar:** guardá `decision.csv` y la salida de tu simulación.

## 6. La fábrica de barriletes (25 min)

En papel y **sin ayuda**. Caso ficticio.

Una fábrica de barriletes tiene cinco equipos: `corte`, `costura`, `planos`, que guarda los diseños, `caja` y `portatil`, que se lleva a las ferias. Las listas están completas: no hay más reglas, pruebas ni registros que estos. Las dos formas que anotaron para K1 son copiar todo «de una vez» o «de a poco».

| Hipótesis | Fuente | Dónde podría pasar | Regla, con la versión de hoy |
| --- | --- | --- | --- |
| K1: alguien copia los planos afuera | flujos | los cinco | V1, versión 3 |
| K2: alguien cambia los precios por su cuenta | base | `caja` | V2, versión 1, y V3, versión 1 |
| K3: el servicio «facturas» actúa fuera de su horario | ingresos | `planos`, `caja` | Ninguna |

| Fuente | Horas distintas con señal ayer |
| --- | --- |
| flujos | `corte` 24, `costura` 24, `planos` 24, `caja` 24, `portatil` 10 |
| base | `caja` 24 |
| ingresos | `planos` 24, `caja` 0 |

| Prueba | Regla | Equipo | Qué se probó | Se esperaba | Salió |
| --- | --- | --- | --- | --- | --- |
| 1 | V1, versión 3 | `corte` | de una vez | avisa | avisa |
| 2 | V1, versión 3 | `costura` | un caso permitido | no avisa | no avisa |
| 3 | V1, versión 2 | `planos` | de una vez | avisa | avisa |
| 4 | V1, versión 3 | `planos` | de a poco | avisa | no avisa |
| 5 | V1, versión 3 | `caja` | de una vez | avisa | avisa |
| 6 | V1, versión 3 | `portatil` | de una vez | avisa | avisa |
| 7 | V2, versión 1 | `caja` | un precio cambiado a mano | avisa | avisa |

Nadie anotó a qué hora se prende y se apaga cada equipo.

**A.** Armá la tabla de cobertura: ocho filas, con lo que decide cada una.

**B.** Para cada frase de este informe, decí si se sostiene, si está equivocada o si falta evidencia, y con qué dato:

1. «Tres reglas para tres hipótesis: ninguna queda sin regla.»
2. «Desde `planos`, la regla de hoy avisa con cualquiera de las dos formas de copiar.»
3. «La prueba 2 mostró que la regla avisa en `costura`.»
4. «En `caja`, la versión de hoy avisó cuando se copió de una vez.»
5. «Las 14 horas que faltan de `portatil` son las que estuvo apagada.»
6. «Ayer “facturas” no actuó fuera de horario en `caja`: no hay ningún evento.»

**C.** Hay cuatro horas. Volver a probar V1 en `planos` lleva 1; en `costura`, 1; escribir y probar una regla para K3 en `planos`, 4; averiguar por qué `portatil` manda de a ratos, 3. ¿Qué hacés? Escribí tu motivo y la nota de **un** hueco que aceptás.

**Para retomar:** guardá las tres respuestas antes de abrir la solución.

## Salidas guardadas

Son salidas reales de este laboratorio, del 23 de diciembre de 2026, con Python 3.14.3 y SQLite 3.53.4 en macOS. Su `probar.sh` comprueba que en Ubuntu 24.04 salgan iguales. Los datos son siempre los mismos, así que en tu máquina también tienen que coincidir. Las tablas largas, como `pruebas` y `formas`, están en `datos.sql`, que se lee con cualquier editor de texto.

**Salidas A.** `python3 cobertura.py consulta senales.sql`:

```text
fuente   | equipo   | filas | horas
-------- | -------- | ----- | -----
agente   | catalogo | 24    | 24
agente   | puesto-1 | 24    | 24
agente   | puesto-2 | 24    | 24
base     | catalogo | 24    | 24
flujos   | archivos | 24    | 24
flujos   | catalogo | 24    | 24
flujos   | puesto-1 | 24    | 24
flujos   | puesto-2 | 24    | 24
flujos   | puesto-3 | 24    | 24
flujos   | respaldo | 24    | 24
ingresos | archivos | 24    | 24
ingresos | catalogo | 24    | 24
ingresos | movil-1  | 24    | 24
ingresos | movil-2  | 24    | 23
ingresos | puesto-1 | 24    | 24
ingresos | puesto-2 | 24    | 24
ingresos | puesto-3 | 24    | 24
ingresos | respaldo | 24    | 24
(18 filas)
```

**Salidas B.** `python3 cobertura.py ensayar`:

```text
intentos        avisa     falla varias veces y al final entra
a-la-primera    no avisa  entra sin fallar, con una contraseña que ya conoce
sesion-abierta  no avisa  usa la sesión que otra persona dejó abierta, sin ingresar
```

**Salidas C.** `python3 cobertura.py simular T1 T6`:

```text
T1 (3 h): probar R1 en puesto-2, puesto-3 y movil-1
T6 (4 h): escribir una regla para H10 y probarla en los tres servidores
Son 7 horas de 10. Así quedaría si todo sale bien:
hipotesis | equipo   | antes                | ahora
--------- | -------- | -------------------- | -------
H01       | movil-1  | con regla sin probar | probada
H01       | puesto-2 | con regla sin probar | probada
H01       | puesto-3 | con regla sin probar | probada
H10       | archivos | con dato y sin regla | probada
H10       | catalogo | con dato y sin regla | probada
H10       | respaldo | con dato y sin regla | probada
(6 filas)
sin dato: 16 -> 16
con dato y sin regla: 15 -> 12
con regla sin probar: 12 -> 9
probada: 12 -> 18
H01 «intentos»: se veía en 4 de 9 equipos y ahora en 7.
H10 «borrar»: se veía en 0 de 3 equipos y ahora en 3.
```
