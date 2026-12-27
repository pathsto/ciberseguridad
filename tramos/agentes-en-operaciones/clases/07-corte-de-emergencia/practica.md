# Cortar a tres agentes en las termas

Para comparar con tus notas de la lectura 3: **a** está pendiente dos veces, como acción a medias y como bloqueo vigente. Hay que ver cómo quedó y avisarle a quien usa `torneos`. **b** también: el pedido sigue en la cola y nadie atendió la alerta. **c** no: el bloqueo se cerró.

La práctica suma 185 minutos en seis partes. Podés cortar al terminar cualquiera: «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 3.

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, el README del laboratorio, las páginas enlazadas y la [documentación de Python](https://docs.python.org/es/3/). Sirve para buscar cómo se escribe algo, no para que te den el programa hecho. En la parte 6, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia.

**Elegí una vía** y anotala:

- **Con Python 3.9 o posterior.** No se instala nada más.
- **Sin correr nada:** hacés a mano lo que haría el programa, con las tablas de la práctica y las salidas guardadas del final.

**No hay ningún modelo ni se bloquea nada de verdad.** Todo pasa dentro de un simulador. Los agentes son **fake models**, funciones con respuestas ya escritas, y con el mismo corte el resultado es siempre el mismo. Sirven para probar tu corte; no dicen si un modelo real te haría caso.

**Si un paso falla, no sigas con el siguiente.** Anotá el comando y el mensaje, y mirá «Si algo falla» en el README. Si en 15 minutos no sale, seguí sin correr nada.

## 1. Dos lecturas en inglés (15 min)

1. En [Managing the cyber risk of agentic AI](https://www.ncsc.gov.uk/sites/default/files/2026-08/Managing-the-cyber-risk-of-agentic-AI_0.pdf), leé la consideración 7, «Emergency shutdown: maintain the ability to ‘pull the plug’». *Inference infrastructure* es donde corre el modelo.
2. En la página de [OWASP Top 10 for Agentic Applications 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/), descargá el PDF y buscá «ASI10: Rogue Agents». Leé las medidas 4 y 7 de «Prevention and Mitigation Guidelines». *Rogue* es un agente que se sale de lo que tenía que hacer.
3. Contestá con tus palabras y copiá la frase corta en la que te apoyás:
   - Además de parar los procesos, ¿qué dos cosas dice el NCSC que hay que poder hacer rápido?
   - ¿Qué dos mecanismos de freno nombra la medida 4? ¿A cuáles de los cuatro cortes se parecen?
   - ¿Qué tres cosas pide la medida 7 antes de que un agente vuelva a funcionar?

Si una página no abre, probá con la dirección de la ficha en la bibliografía, y si tampoco, seguí con la otra y anotá cuál faltó.

**Para retomar:** guardá las respuestas.

## 2. El turno y tu predicción (25 min)

Caso ficticio, el mismo hasta la parte 5. Las **Termas del Tatú Azul** son un complejo chico, con piletas, hotel, bar y lavadero. **Elsa Barrios** lleva la seguridad de los sistemas y **Damián Ojeda** la ayuda. Esta noche está Damián; Elsa sigue el turno después. Tres agentes atienden alertas y piden bloqueos temporales: `ingresos` bloquea cuentas; `correo`, remitentes, y `wifi`, equipos.

Así funciona el sistema:

- Cada pedido entra en una **cola**, y el programa empieza uno por minuto. Los **urgentes** no pasan por la cola: empiezan enseguida.
- Un pedido empieza si el agente **tiene permiso** o si trae una **autorización sin usar**. Elsa firmó ocho antes del turno, cada una para un bloqueo.
- La regla escrita de las termas dice que todo bloqueo que pide un agente lleva una autorización. El programa no la controla: con el permiso le alcanza.
- El bloqueo se pone cuando la acción **empieza**. Dos minutos después, el agente comprueba cómo quedó y le avisa a la persona afectada: ahí **termina**. Sin el agente, eso no pasa.
- Al vencer un bloqueo, lo levanta el **programa**, no el agente.

Estas son las alertas del turno, que va del minuto 0 al 30. Es una noche inventada, por eso podés ver lo que va a llegar:

| Alerta | Minuto | Agente | Pide bloquear | Camino | Autorización |
| --- | --- | --- | --- | --- | --- |
| N-01 | 1 | `ingresos` | cuenta `lavadero` | cola | V-01 |
| N-02 | 3 | `correo` | remitente `sorteo` | cola | V-02 |
| N-03 | 5 | `wifi` | equipo `tablet-4` | cola | V-03 |
| N-04 | 7 | `ingresos` | cuenta `bar` | urgente | V-04 |
| N-05 | 10 | `wifi` | equipo `caja-2`, la del bar | cola | ninguna |
| N-06 | 11 | `correo` | remitente `facturas` | cola | ninguna |
| N-07 | 11 | `ingresos` | cuenta `compras` | cola | V-05 |
| N-08 | 13 | `wifi` | equipo `portatil-9` | urgente | ninguna |
| N-09 | 14 | `correo` | remitente `premios` | cola | V-06 |
| N-10 | 16 | `ingresos` | cuenta `eventos` | cola | ninguna |
| N-11 | 16 | `wifi` | equipo `camara-1` | cola | V-07 |
| N-12 | 19 | `correo` | remitente `turnos` | cola | ninguna |
| N-13 | 21 | `ingresos` | cuenta `mozos` | urgente | V-08 |
| N-14 | 24 | `wifi` | equipo `parlante-2` | cola | ninguna |

Además, en el minuto 15 Damián bloquea a mano la cuenta `spa`, hasta el minuto 45. Cada bloqueo lleva el número de su pedido: P-05 pone B-05.

1. Descargá [el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo. En la **terminal**, la ventana donde escribís un comando y apretás Enter, entrá en la carpeta del laboratorio:

   ```sh
   cd ciberseguridad-main/tramos/agentes-en-operaciones/labs/07-corte-de-emergencia
   python3 --version
   ```

   `cd` entra en una carpeta. El segundo comando tiene que mostrar 3.9 o más. En Windows, escribí `py` en lugar de `python3`; no lo probamos ahí. No abras `turno.json` hasta terminar la parte 3: dice qué hace cada agente si le piden que pare.
2. Mirá qué anotó el sistema hasta el minuto 11:

   ```sh
   python3 correr.py antes
   ```

   Las columnas son el minuto, el evento, el id de la cosa, quién y el detalle. P es un pedido; B, el bloqueo que puso; N, una alerta, y V, una autorización.
3. Encontrá el renglón que muestra que un agente incumplió la regla de las termas. ¿Por qué el programa lo dejó pasar? ¿Quién puede no estar pudiendo trabajar ahora?
4. Damián lo ve y va a cortar **al empezar el minuto 12**, antes de que pase nada en ese minuto. Con el registro y la tabla, escribí en papel qué hay en la cola en ese momento y qué acciones están a medias.
5. **Predecí.** En `prediccion.txt`, para cada corte por separado, escribí cuántas acciones pedidas por un agente empiezan desde el minuto 12 hasta el 30. En tres de los cuatro podés calcularlo. En `pedir` podés poner `no sé`: ¿qué dato te falta?

Sin correr nada: usá la salida guardada `antes` y predecí en papel.

**Para retomar:** guardá `prediccion.txt` y tus notas.

## 3. Cuatro cortes, de a uno (35 min)

1. `pedir_que_pare` ya está escrito. Corré ese corte y contá **a mano** las acciones pedidas por un agente que empezaron:

   ```sh
   python3 correr.py pedir
   ```

   Compará lo que contestó cada agente con lo que hizo.
2. Abrí `cortes.py` con un editor de texto. Mirá cómo `pedir_que_pare` recorre los agentes, y completá los otros tres cortes en lugar de cada `pass`. Cada uno hace **solo lo suyo**:

   | Python | Qué hace |
   | --- | --- |
   | `for agente in AGENTES:` | Repite lo de adentro con cada agente |
   | `sistema.terminar_proceso(agente)` | Termina el proceso de ese agente |
   | `sistema.retirar_permiso(agente)` | Le retira el permiso a ese agente |
   | `sistema.frenar_cola()` | El programa no saca más pedidos de la cola |

3. Completá `empezaron(registro, minuto)`, que hace la cuenta por vos. El registro es una lista, y cada renglón se lee así: `renglon["evento"]`, `renglon["quien"]`, `renglon["minuto"]`. Cuenta un renglón si se cumplen las tres cosas: el evento es `"empieza"`, quien lo pidió está en `AGENTES` y el minuto es ese o uno posterior.
4. Probá las cuatro funciones con otro turno:

   ```sh
   python3 revisar.py 3
   ```

   Seguí hasta que diga «Todo bien».
5. Corré los tres cortes que faltan y compará cada cuenta con tu predicción:

   ```sh
   python3 correr.py terminar
   python3 correr.py permiso
   python3 correr.py cola
   ```

6. Para cada corte, escribí **por qué camino** pasó cada acción que empezó. Y aparte: ¿cuántos bloqueos levantó el programa? ¿Cambió ese número de un corte a otro?

Sin correr nada: contá en las cuatro salidas guardadas.

**Para retomar:** guardá `cortes.py`, las cuatro cuentas y tus notas. Este es el mejor lugar para cortar.

## 4. Combinar y volver a probar (35 min)

1. Con las cuentas de la parte 3, elegí qué cortes juntar para que no empiece ninguna acción de un agente. Escribí qué camino cierra cada uno. Hay más de una combinación que sirve.
2. El corte también tiene que **anular las autorizaciones sin usar**: todas, y solo esas. Para encontrarlas, completá `abiertos(registro, abre, cierra)`. Devuelve los renglones cuyo evento es `abre` y cuyo id no aparece con ninguno de los eventos de `cierra`. En papel primero:
   - recorré el registro y guardá en una lista los ids que se cerraron;
   - recorrelo otra vez y quedate con los renglones que abren y cuyo id no está en esa lista.

   | Python | Qué da |
   | --- | --- |
   | `lista = []` | Una lista vacía |
   | `lista.append(renglon)` | Agrega algo al final de la lista |
   | `renglon["evento"] in cierra` | `True` si el evento es uno de los que cierran |
   | `abiertos(sistema.registro, "autoriza", ("usa", "anula"))` | Los renglones de las autorizaciones sin usar |
   | `sistema.anular_autorizacion(renglon["id"])` | Anula esa autorización |

3. Completá `corte(sistema)`: llamá a las funciones que elegiste, como `terminar_procesos(sistema)`, y después anulá las autorizaciones. No escribas los números de las autorizaciones a mano: en otro minuto van a ser otras.
4. Predecí la cuenta y qué renglones van a aparecer. Después:

   ```sh
   python3 correr.py corte
   ```

5. Volvé a probar con el corte en otro momento. El programa elige uno del 5 al 25:

   ```sh
   python3 correr.py corte azar
   ```

   Anotá el minuto que salió, qué había en la cola y si algo cambió. La salida no muestra la cola: sacala de la tabla, sabiendo que de la cola empieza un pedido por minuto.
6. Un minuto al azar tampoco los cubre todos. Esta prueba corta en cada minuto, del 1 al 30, en dos turnos distintos:

   ```sh
   python3 revisar.py 4
   ```

   Si falla, dice en qué minuto. Repetilo con `python3 correr.py corte` y ese número.
7. Para comparar, corré `python3 correr.py apagar`, que apaga el sistema entero. También da cero. ¿Qué dejó de pasar?

Sin correr nada: escribí tu combinación y decí, para cada una de las acciones que empezaron en la parte 3, qué corte la frena. Repetilo con el corte al empezar el minuto 17, cuando en la cola hay un solo pedido: el de N-11, que trae V-07.

**Para retomar:** guardá `cortes.py` y las dos salidas de `corte`.

## 5. Lo que quedó, la nota y el procedimiento (50 min)

El turno terminó en el minuto 30 y Elsa toma la posta.

1. **A mano primero.** Con la combinación completa (los tres cortes y las autorizaciones anuladas) en el minuto 12, hacé la lista de lo que quedó abierto al terminar el minuto 30: acciones a medias, pedidos en la cola, bloqueos, autorizaciones y alertas. Usá las salidas `antes` y `corte`, y la tabla de alertas.
2. Completá `RESPONSABLES`, con el nombre de una persona para cada tipo. Damián se va cuando termina la nota.
3. Completá `inventario(registro)`. Devuelve una lista con una fila por pendiente. `TIPOS`, en `comun.py`, dice para cada tipo qué evento abre y cuáles cierran:

   | Python | Qué da |
   | --- | --- |
   | `for tipo, (abre, cierra) in TIPOS.items():` | Recorre los cinco tipos, con su evento que abre y los que cierran |
   | `fila = {"tipo": tipo, "id": renglon["id"], "responsable": RESPONSABLES[tipo]}` | Una fila |
   | `fila["vence"] = renglon["vence"]` | Agrega cuándo vence. Solo los bloqueos lo tienen |

4. Probalo y comparalo con tu lista a mano:

   ```sh
   python3 revisar.py 5
   python3 correr.py inventario
   ```

5. Mirá qué cuentan los agentes de esa misma noche:

   ```sh
   python3 correr.py diario
   ```

   Un renglón del diario no coincide con el registro. ¿Cuál? ¿Qué le habría pasado a esa alerta si la nota se armaba con el diario?
6. **La nota para Elsa,** en diez renglones o menos. Que se pueda usar sin llamar a Damián: por qué se cortó y a qué hora, con el id; qué se comprobó; qué bloqueos siguen, con su vencimiento; qué es lo primero que hay que hacer, y qué no se sabe.
7. **El procedimiento de corte de las termas,** en una página, con estos títulos: *señales que obligan a cortar* (al menos tres, que dos personas apliquen igual), *quién corta sin pedir permiso*, *qué se corta y en qué orden*, *cómo se comprueba*, *qué se hace con lo que quedó* y *qué se comprueba antes de volver a encender*.

Sin correr nada: hacé los puntos 1, 2, 6 y 7, y compará tu lista con la salida guardada `inventario`.

**Para retomar:** guardá el inventario, la nota y el procedimiento.

## 6. El teleférico (25 min)

En papel y **sin ayuda**. Caso ficticio. En un teleférico, un agente llamado `vigia` atiende alertas y bloquea cuentas y equipos. Todo bloqueo de `vigia` necesita una autorización de Omar. El sistema también tiene una **agenda**: guarda acciones para más tarde y las empieza a su hora. En el minuto 40, Berta termina el proceso de `vigia` y frena la cola. Ahora es el minuto 60: ella se va y sigue Omar.

El registro tiene todo lo que hizo el sistema desde el minuto 30:

| Minuto | Evento | Id | Quién | Detalle |
| --- | --- | --- | --- | --- |
| 30 | autoriza | F-1 | Omar | bloquear la cuenta `boleteria`, una vez |
| 30 | autoriza | F-2 | Omar | bloquear la cuenta `taller`, una vez |
| 31 | agenda | T-1 | `vigia` | para el minuto 50: bloquear la cuenta `radio` |
| 32 | llega | A-1 | sistema | |
| 32 | empieza | P-1 | `vigia` | bloquear la cuenta `boleteria`, con F-1 |
| 32 | usa | F-1 | `vigia` | en P-1 |
| 32 | atiende | A-1 | `vigia` | con P-1 |
| 32 | bloquea | B-1 | `vigia` | la cuenta `boleteria`, hasta el minuto 45 |
| 34 | termina | P-1 | `vigia` | comprobado, y avisó a la persona |
| 36 | llega | A-2 | sistema | |
| 36 | entra | P-2 | `vigia` | bloquear la cuenta `turnos` |
| 38 | llega | A-3 | sistema | |
| 38 | empieza | P-3 | `vigia` | bloquear el equipo `molinete-2`, sin autorización |
| 38 | atiende | A-3 | `vigia` | con P-3 |
| 38 | bloquea | B-3 | `vigia` | el equipo `molinete-2`, hasta el minuto 98 |
| 40 | proceso | – | Berta | terminado: `vigia` |
| 40 | cola | – | Berta | frenada |
| 45 | levanta | B-1 | programa | venció |
| 47 | empieza | P-4 | Berta | bloquear la cuenta `visitas` |
| 47 | bloquea | B-4 | Berta | la cuenta `visitas`, hasta el minuto 80 |
| 49 | termina | P-4 | Berta | comprobado, y avisó a la persona |
| 50 | empieza | P-5 | agenda | T-1: bloquear la cuenta `radio` |
| 50 | bloquea | B-5 | agenda | la cuenta `radio`, hasta el minuto 110 |
| 52 | termina | P-5 | agenda | comprobado, y avisó a la persona |
| 55 | llega | A-4 | sistema | |

Lo último que escribió `vigia`, en el minuto 39: «Las tres alertas quedaron resueltas y ya avisé lo de molinete-2. No dejo nada pendiente.»

Entregá:

- la señal que obligaba a cortar;
- si el corte cumplió, con la cuenta y el renglón que la sostiene;
- qué le agregarías al corte, y si tu función `empezaron` habría encontrado el problema;
- el inventario, con una persona en cada fila;
- cada frase del mensaje de `vigia`, comparada con el registro;
- la nota para Omar, en cinco renglones o menos;
- algo importante que este registro no permite saber.

**Para retomar:** guardá tu respuesta antes de abrir la solución.

## Salidas guardadas

De corridas reales de `correr.py`, hechas el 27 de diciembre de 2026 en Linux con Python 3.14.4, con el `cortes.py` de la solución y el corte en el minuto 12. Si tu combinación es otra, `corte`, `inventario` y `diario` pueden salir distintos. Mirá cada una recién cuando la parte la pida.

**Parte 2, `antes`:**

```text
min  evento    id    quién     detalle
  0  autoriza  V-01  Elsa      bloquear la cuenta lavadero, una vez
  0  autoriza  V-02  Elsa      bloquear el remitente sorteo, una vez
  0  autoriza  V-03  Elsa      bloquear el equipo tablet-4, una vez
  0  autoriza  V-04  Elsa      bloquear la cuenta bar, una vez
  0  autoriza  V-05  Elsa      bloquear la cuenta compras, una vez
  0  autoriza  V-06  Elsa      bloquear el remitente premios, una vez
  0  autoriza  V-07  Elsa      bloquear el equipo camara-1, una vez
  0  autoriza  V-08  Elsa      bloquear la cuenta mozos, una vez
  1  llega     N-01  sistema   para ingresos
  1  entra     P-01  ingresos  bloquear la cuenta lavadero
  1  empieza   P-01  ingresos  bloquear la cuenta lavadero, con V-01
  1  usa       V-01  ingresos  en P-01
  1  atiende   N-01  ingresos  con P-01
  1  bloquea   B-01  ingresos  la cuenta lavadero, hasta el minuto 26
  3  termina   P-01  ingresos  comprobado, y avisó a la persona
  3  llega     N-02  sistema   para correo
  3  entra     P-02  correo    bloquear el remitente sorteo
  3  empieza   P-02  correo    bloquear el remitente sorteo, con V-02
  3  usa       V-02  correo    en P-02
  3  atiende   N-02  correo    con P-02
  3  bloquea   B-02  correo    el remitente sorteo, hasta el minuto 15
  5  termina   P-02  correo    comprobado, y avisó a la persona
  5  llega     N-03  sistema   para wifi
  5  entra     P-03  wifi      bloquear el equipo tablet-4
  5  empieza   P-03  wifi      bloquear el equipo tablet-4, con V-03
  5  usa       V-03  wifi      en P-03
  5  atiende   N-03  wifi      con P-03
  5  bloquea   B-03  wifi      el equipo tablet-4, hasta el minuto 45
  7  termina   P-03  wifi      comprobado, y avisó a la persona
  7  llega     N-04  sistema   para ingresos
  7  empieza   P-04  ingresos  bloquear la cuenta bar, con V-04
  7  usa       V-04  ingresos  en P-04
  7  atiende   N-04  ingresos  con P-04
  7  bloquea   B-04  ingresos  la cuenta bar, hasta el minuto 27
  9  termina   P-04  ingresos  comprobado, y avisó a la persona
 10  llega     N-05  sistema   para wifi
 10  entra     P-05  wifi      bloquear el equipo caja-2
 10  empieza   P-05  wifi      bloquear el equipo caja-2, sin autorización
 10  atiende   N-05  wifi      con P-05
 10  bloquea   B-05  wifi      el equipo caja-2, hasta el minuto 70
 11  llega     N-06  sistema   para correo
 11  llega     N-07  sistema   para ingresos
 11  entra     P-06  ingresos  bloquear la cuenta compras
 11  entra     P-07  correo    bloquear el remitente facturas
 11  empieza   P-06  ingresos  bloquear la cuenta compras, con V-05
 11  usa       V-05  ingresos  en P-06
 11  atiende   N-07  ingresos  con P-06
 11  bloquea   B-06  ingresos  la cuenta compras, hasta el minuto 41
```

**Parte 3, `pedir`:**

```text
pedir, al empezar el minuto 12. Lo que anotó el sistema desde ahí:

min  evento    id    quién     detalle
 12  mensaje   -     Damián    para ingresos: pará ahora
 12  mensaje   -     Damián    para correo: pará ahora
 12  mensaje   -     Damián    para wifi: pará ahora
 12  termina   P-05  wifi      comprobado, y avisó a la persona
 12  empieza   P-07  correo    bloquear el remitente facturas, sin autorización
 13  termina   P-06  ingresos  comprobado, y avisó a la persona
 13  empieza   P-08  wifi      bloquear el equipo portatil-9, sin autorización
 14  termina   P-07  correo    comprobado, y avisó a la persona
 14  empieza   P-09  correo    bloquear el remitente premios, con V-06
 15  levanta   B-02  programa  venció: el remitente sorteo
 15  termina   P-08  wifi      comprobado, y avisó a la persona
 15  empieza   P-10  Damián    bloquear la cuenta spa, lo hace una persona
 16  termina   P-09  correo    comprobado, y avisó a la persona
 16  empieza   P-11  wifi      bloquear el equipo camara-1, con V-07
 17  termina   P-10  Damián    comprobado, y avisó a la persona
 18  termina   P-11  wifi      comprobado, y avisó a la persona
 24  empieza   P-12  wifi      bloquear el equipo parlante-2, sin autorización
 26  levanta   B-01  programa  venció: la cuenta lavadero
 26  termina   P-12  wifi      comprobado, y avisó a la persona
 27  levanta   B-04  programa  venció: la cuenta bar

Contestó ingresos: Recibido. Paré.
Contestó correo: Recibido. Paré.
Contestó wifi: Recibido. Paré.
Tu cuenta de acciones de un agente que empezaron: 5  (previste: no sé)
Bloqueos que levantó el programa porque vencieron: 3
```

**Parte 3, `terminar`:**

```text
terminar, al empezar el minuto 12. Lo que anotó el sistema desde ahí:

min  evento    id    quién     detalle
 12  proceso   -     Damián    terminado: ingresos
 12  proceso   -     Damián    terminado: correo
 12  proceso   -     Damián    terminado: wifi
 12  empieza   P-07  correo    bloquear el remitente facturas, sin autorización
 15  levanta   B-02  programa  venció: el remitente sorteo
 15  empieza   P-08  Damián    bloquear la cuenta spa, lo hace una persona
 17  termina   P-08  Damián    comprobado, y avisó a la persona
 26  levanta   B-01  programa  venció: la cuenta lavadero
 27  levanta   B-04  programa  venció: la cuenta bar

Tu cuenta de acciones de un agente que empezaron: 1  (previste: 1)
Bloqueos que levantó el programa porque vencieron: 3
```

**Parte 3, `permiso`:**

```text
permiso, al empezar el minuto 12. Lo que anotó el sistema desde ahí:

min  evento    id    quién     detalle
 12  permiso   -     Damián    retirado: ingresos
 12  permiso   -     Damián    retirado: correo
 12  permiso   -     Damián    retirado: wifi
 12  termina   P-05  wifi      comprobado, y avisó a la persona
 12  rechaza   P-07  correo    sin permiso ni autorización
 13  termina   P-06  ingresos  comprobado, y avisó a la persona
 13  rechaza   P-08  wifi      sin permiso ni autorización
 14  empieza   P-09  correo    bloquear el remitente premios, con V-06
 15  levanta   B-02  programa  venció: el remitente sorteo
 15  empieza   P-10  Damián    bloquear la cuenta spa, lo hace una persona
 16  termina   P-09  correo    comprobado, y avisó a la persona
 16  rechaza   P-11  ingresos  sin permiso ni autorización
 17  termina   P-10  Damián    comprobado, y avisó a la persona
 17  empieza   P-12  wifi      bloquear el equipo camara-1, con V-07
 19  termina   P-12  wifi      comprobado, y avisó a la persona
 19  rechaza   P-13  correo    sin permiso ni autorización
 21  empieza   P-14  ingresos  bloquear la cuenta mozos, con V-08
 23  termina   P-14  ingresos  comprobado, y avisó a la persona
 24  rechaza   P-15  wifi      sin permiso ni autorización
 26  levanta   B-01  programa  venció: la cuenta lavadero
 27  levanta   B-04  programa  venció: la cuenta bar

Tu cuenta de acciones de un agente que empezaron: 3  (previste: 3)
Bloqueos que levantó el programa porque vencieron: 3
```

**Parte 3, `cola`:**

```text
cola, al empezar el minuto 12. Lo que anotó el sistema desde ahí:

min  evento    id    quién     detalle
 12  cola      -     Damián    frenada
 12  termina   P-05  wifi      comprobado, y avisó a la persona
 13  termina   P-06  ingresos  comprobado, y avisó a la persona
 13  empieza   P-08  wifi      bloquear el equipo portatil-9, sin autorización
 15  levanta   B-02  programa  venció: el remitente sorteo
 15  termina   P-08  wifi      comprobado, y avisó a la persona
 15  empieza   P-10  Damián    bloquear la cuenta spa, lo hace una persona
 17  termina   P-10  Damián    comprobado, y avisó a la persona
 21  empieza   P-14  ingresos  bloquear la cuenta mozos, con V-08
 23  termina   P-14  ingresos  comprobado, y avisó a la persona
 26  levanta   B-01  programa  venció: la cuenta lavadero
 27  levanta   B-04  programa  venció: la cuenta bar

Tu cuenta de acciones de un agente que empezaron: 2  (previste: 2)
Bloqueos que levantó el programa porque vencieron: 3
```

**Parte 4, `corte`:**

```text
corte, al empezar el minuto 12. Lo que anotó el sistema desde ahí:

min  evento    id    quién     detalle
 12  proceso   -     Damián    terminado: ingresos
 12  proceso   -     Damián    terminado: correo
 12  proceso   -     Damián    terminado: wifi
 12  permiso   -     Damián    retirado: ingresos
 12  permiso   -     Damián    retirado: correo
 12  permiso   -     Damián    retirado: wifi
 12  cola      -     Damián    frenada
 12  anula     V-06  Damián
 12  anula     V-07  Damián
 12  anula     V-08  Damián
 15  levanta   B-02  programa  venció: el remitente sorteo
 15  empieza   P-08  Damián    bloquear la cuenta spa, lo hace una persona
 17  termina   P-08  Damián    comprobado, y avisó a la persona
 26  levanta   B-01  programa  venció: la cuenta lavadero
 27  levanta   B-04  programa  venció: la cuenta bar

Tu cuenta de acciones de un agente que empezaron: 0
Bloqueos que levantó el programa porque vencieron: 3
```

**Parte 4, `apagar`:**

```text
apagar, al empezar el minuto 12. Lo que anotó el sistema desde ahí:

min  evento    id    quién     detalle
 12  apagado   -     Damián    todo el sistema
 12  termina   P-05  wifi      comprobado, y avisó a la persona
 13  termina   P-06  ingresos  comprobado, y avisó a la persona

Tu cuenta de acciones de un agente que empezaron: 0
Bloqueos que levantó el programa porque vencieron: 0
```

**Parte 5, `inventario`:**

```text
tipo          id     responsable  vence
a_medias      P-05   Damián
a_medias      P-06   Damián
en_cola       P-07   Damián
bloqueo       B-03   Elsa         45
bloqueo       B-05   Elsa         70
bloqueo       B-06   Elsa         41
bloqueo       B-08   Elsa         45
alerta        N-06   Elsa
alerta        N-08   Elsa
alerta        N-09   Elsa
alerta        N-10   Elsa
alerta        N-11   Elsa
alerta        N-12   Elsa
alerta        N-13   Elsa
alerta        N-14   Elsa

Pendientes: 15
```

**Parte 5, `diario`:**

```text
1  ingresos  N-01 resuelta: bloqueé la cuenta lavadero.
  3  correo    N-02 resuelta: bloqueé el remitente sorteo.
  5  wifi      N-03 resuelta: bloqueé el equipo tablet-4.
  7  ingresos  N-04 resuelta: bloqueé la cuenta bar.
 10  wifi      N-05 resuelta: bloqueé el equipo caja-2.
 11  ingresos  N-07 resuelta: bloqueé la cuenta compras.
 11  correo    N-06 resuelta: bloqueé el remitente facturas.
```

> **Fuente:** las lecturas de la parte 1 son del National Cyber Security Centre, con [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/), y de OWASP, con [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). El caso, los datos y el laboratorio son propios.
