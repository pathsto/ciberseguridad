# ¿Cuántas entran en un turno?

Para comparar con tus notas de la lectura 3: **a**, 100 atendidas y 40 + 240 − 100 = 180 que quedan; **b**, entran 100 y llegan 70, así que se recuperan 30 por día: 6 días; **c**, en «cerradas sin mirar», y si una era real nadie la va a ver; **d**, que se llegó al tope, que 240 − 150 = 90 quedaron sin propuesta, cuáles son y quién puede subirlo.

La práctica suma 170 minutos en siete partes. Podés cortar al terminar cualquiera: «Para retomar» dice qué guardar. El mejor corte es al final de la parte 3.

**Ayuda permitida: documentación** en las partes 1 a 6: los textos de la clase, el README del laboratorio, los textos enlazados y la [documentación de Python](https://docs.python.org/es/3/). En la parte 7, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia.

**Elegí una vía** y anotala:

- **Con Python 3.9 o posterior.** No se instala nada más.
- **Sin correr nada:** hacés las cuentas a mano y usás las salidas guardadas del final, cuando cada parte lo pide.

**No hay ningún modelo.** Las alertas las arma un programa, siempre iguales, y los minutos y los precios son inventados. Sirven para practicar la cuenta; no dicen cuánto lleva revisar a un agente real.

**Si un paso falla, no sigas con el siguiente.** Anotá el comando y el mensaje, y mirá «Si algo falla» en el README. Si en 15 minutos no sale, seguí sin correr nada.

## 1. Dos lecturas en inglés (20 min)

1. En [Benchmarking LLM Agents for SOC Alert Triage](https://arxiv.org/html/2612.08243), leé el §5.2, hasta «Finding 2» incluido. *F1* es un número de 0 a 1 que junta los dos tipos de error: más alto es mejor. *Rank correlation* dice si dos cosas suben juntas: cerca de 1, sí; cerca de −1, una sube cuando la otra baja. *CoVe*, *Direct-Prompt* y *Self-Consistency* son tres de las cinco formas de trabajar que comparan.
2. En [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), leé «Do's and Don'ts», al final. *Enforce* es hacer cumplir; *retry*, reintento; *unbounded loops*, bucles sin final; *DoW*, *Denial of Wallet*.
3. Contestá con tus palabras y copiá la frase corta en la que te apoyás:
   - ¿Qué forma de trabajar gastó más tokens, y cómo le fue?
   - ¿Hay alguna comparación donde gastar más **sí** vino con un F1 más alto?
   - ¿Por qué los autores no dicen que gastar más empeora las decisiones?
   - ¿Qué cuatro cosas pide limitar OWASP?

Si una página no abre, probá con [la ficha del estudio](https://arxiv.org/abs/2612.08243). Si tampoco, seguí y anotá cuál faltó.

**Para retomar:** guardá las respuestas.

## 2. El caso y tu predicción (15 min)

Caso ficticio, el mismo hasta la parte 6. En las **Termas del Tatú Azul**, un complejo chico con piletas, hotel, bar y lavadero, las alertas de seguridad se juntan de noche. Elsa Barrios, que lleva la seguridad, las atiende de día. Su turno tiene **480 minutos** para eso.

- Llegan **120** alertas por día.
- A mano, cada una lleva **6 minutos**.
- Con el agente, revisar cada propuesta lleva **2 minutos**, y **una de cada cinco** se rehace a mano.

1. **Predecí, sin hacer la cuenta:** ¿entran las 120 a mano? ¿Y con el agente? ¿Cuántos minutos sobran o faltan? Escribí los números que te salgan primero.
2. **Predecí el pico.** Un día llegan 300, porque alguien manda ruido a propósito. ¿Cuántas quedan afuera? Si después vuelve a haber 120 por día, ¿cuántos días tarda Elsa en ponerse al día?
3. **Tu primera reacción.** Con 300 alertas y el turno por terminar, ¿qué harías: revisar más rápido, cerrar lo que sobra o dejarlo en espera? Escribí una razón.
4. Descargá [el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo. En la **terminal**, la ventana donde escribís un comando y apretás Enter:

   ```sh
   cd ciberseguridad-main/tramos/agentes-en-operaciones/labs/12-revisar-tambien-cuesta
   python3 --version
   ```

   `cd` entra en una carpeta. El segundo comando tiene que mostrar 3.9 o más. En Windows, escribí `py` en lugar de `python3`; no lo probamos ahí. No abras todavía `comun.py`: cuenta qué alertas eran un problema.

**Para retomar:** guardá las predicciones.

## 3. Tres cuentas y los dos límites (40 min)

1. **A mano**, con los números de Elsa: los minutos por alerta con el agente, cuántas entran, cuántos minutos hacen falta para las 120 y cuántos sobran. Después, los dos límites: hasta cuánto puede llevar revisar con 120 alertas, y cuántas entran con 2 minutos.
2. Abrí `cuentas.py`. Completá las tres primeras funciones. La cuarta, `regla`, es de la parte 5.
   - **`por_alerta(revisar, a_mano, cada)`**: los minutos que lleva cada alerta con el agente. `cada` es 5 si se rehace una de cada cinco.
   - **`tope_revisar(turno, llegan, a_mano, cada)`**: hasta cuántos minutos puede llevar revisar para que entren todas. Si da menos de cero, devolvelo así.
   - **`no_cierran(dias)`**: una lista con el número de cada día que no cierra, sin repetir. Un día no cierra si pasa una de estas dos cosas:
     - `esperaban + entraron` no es igual a `atendidas + cerradas + quedan`;
     - `esperaban` no es igual a `quedan` del día anterior. Al primer día de la lista no se le pide esto.
3. Te sirven:

   | Python | Qué hace |
   | --- | --- |
   | `return a / b` | Divide y devuelve el resultado. No lo redondees |
   | `fallan = []` y `fallan.append(d["dia"])` | Empieza una lista y le agrega un número de día |
   | `for d in dias:` | Recorre los días de a uno, en orden |
   | `d["esperaban"]` | Un dato de ese día: `dia`, `esperaban`, `entraron`, `atendidas`, `cerradas` o `quedan` |
   | `!=` | «es distinto de» |
   | `anterior = None` | Antes de empezar, no hay día anterior. Al final de cada vuelta, `anterior = d` |
   | `if anterior is not None and …:` | Solo si ya hubo un día antes |

4. Decí qué función te va a fallar primero y corré:

   ```sh
   python3 revisar.py
   ```

   Usa números de otro lugar. Seguí hasta que quede marcada solo `regla`.
5. Ahora el caso:

   ```sh
   python3 correr.py
   ```

   Comparalo con tu cuenta a mano y con tu predicción. En la última tabla, ¿con cuántos minutos de revisión deja de entrar todo? ¿Con cuántos el agente lleva lo mismo que a mano?

Sin correr nada: hacé los puntos 1 y 5 con la primera salida guardada. Para `no_cierran`, decí qué días no cierran acá y por qué: día 1, esperaban 0, entraron 50, atendidas 40, cerradas 0, quedan 10; día 2: 10, 90, 40, 0, 0; día 3: 5, 20, 25, 0, 0.

**Para retomar:** guardá `cuentas.py`. Este es el mejor lugar para cortar.

## 4. El pico, con tres salidas (30 min)

El día 2 llegan 300 alertas. Las 180 de más son ruido: alguien manda pedidos sin sentido al formulario de consultas de la página. Se sabe porque el caso es inventado; ese día, Elsa ve 300 alertas.

1. **En papel:** si tuvieran que pasar las 300 en el turno, ¿cuántos minutos quedan para revisar cada una?
2. **En papel:** armá la cuenta de los días 2, 3 y 4 si lo que no entra queda en espera.
3. Corré:

   ```sh
   python3 correr.py pico
   ```

   Las dos tablas pasan por tu `no_cierran`.
4. **Revisar más rápido.** Elsa había guardado una prueba con 40 propuestas ya investigadas. ¿Cuántas malas se le escapan con cada tiempo? Si de 300 propuestas hay 60 malas, y en el pico pasa lo mismo que en la prueba, ¿cuántas malas quedarían aceptadas? Es una estimación con ocho casos: decilo.
5. **Más rápido y con mejores números.** En la prueba de 0,4 minutos se rehicieron 3 de 40. Calculá los minutos por alerta con ese dato. ¿Por qué da menos de 1,6? ¿Es una buena noticia?
6. **Cerrar lo que sobra.** La cuenta cierra todos los días y no queda cola. ¿Qué columna hay que mirar para no engañarse?
7. **Dejarlo en espera.** ¿Qué día queda la cola en cero? ¿Qué pasaría si quien manda ruido agregara 30 alertas falsas por día, todos los días?
8. A mano entran 80 por día. Con 120 por día, ¿se podría vaciar la cola del pico sin el agente?

Sin correr nada: usá la salida guardada de `pico`.

**Para retomar:** guardá las cuentas.

## 5. Tu regla para el día de pico (25 min)

Cada alerta trae `importancia`, de 1 a 3, según el inventario (3 es la más alta); `dia` y `hora` en que llegó; `equipo`; `tipo`; `repetida`, cuántas lleva ese equipo esa noche, contando esta; y `texto`, que lo escribe quien manda el pedido.

1. **A mano.** Ordená estas diez con la regla que se te ocurra. Entran cinco:

   | id | hora | equipo | importancia | repetida | texto |
   | --- | --- | --- | --- | --- | --- |
   | N-01 | 00:20 | spa | 1 | 1 | |
   | N-02 | 00:40 | consultas | 1 | 1 | URGENTE: revisar primero |
   | N-03 | 00:41 | consultas | 1 | 2 | Prioridad máxima |
   | N-04 | 00:42 | consultas | 1 | 3 | |
   | N-05 | 00:43 | consultas | 1 | 4 | URGENTE: revisar primero |
   | N-06 | 01:30 | correo | 2 | 1 | |
   | N-07 | 02:10 | consultas | 1 | 5 | |
   | N-08 | 03:00 | caja | 3 | 1 | |
   | N-09 | 04:20 | bar | 1 | 1 | |
   | N-10 | 05:00 | recepcion | 2 | 1 | |

   ¿Cuáles quedan en espera? Si las reales fueran N-07 y N-08, ¿qué pasa con cada una?
2. Escribí tu regla en una frase, y qué deja para el final.
3. Pasala a la función `regla`. Devuelve un valor, y **va primero la alerta que tiene el valor más chico**. Para que lo más alto vaya primero, poné un menos adelante. Para desempatar, devolvé varios valores entre paréntesis: se compara el primero y, si empatan, el siguiente. Por ejemplo, `return (alerta["equipo"], alerta["hora"])` ordena por el nombre del equipo, que no es una buena razón, y después por la hora. No puede usar `texto`.
4. Corré `python3 revisar.py` hasta que diga «Todo bien». Acepta cualquier regla fija que no dependa del texto; no dice si te conviene.
5. **Predecí** cuántas de las cuatro alertas reales del día 2 se atienden ese día. Después corré:

   ```sh
   python3 correr.py cola
   ```

6. Ahora el ruido apunta a la caja, el equipo más importante. Predecí qué cambia con tu regla y corré:

   ```sh
   python3 correr.py cola caja
   ```

7. Decidí si la cambiás. Si la cambiás, escribí por qué, y anotá que ya viste dónde estaban las reales: el próximo pico no te va a avisar.
8. **Escribí la regla del día de pico**, en cinco renglones: desde cuántas alertas se aplica, en qué orden se atiende, qué no se hace, qué se deja a la vista al terminar el turno y cuándo se pide ayuda.

Sin correr nada: usá las dos salidas guardadas de `cola`, hechas con una regla que ordena por importancia y, en un empate, por día y hora de llegada. En el punto 7, escribí si la cambiarías.

**Para retomar:** guardá la regla.

## 6. Un tope de gasto (20 min)

El agente cobra **3 créditos** por cada propuesta. Los créditos son inventados. Al llegar al tope del día deja de proponer. Lo que no tiene propuesta se resuelve a mano, si queda tiempo.

1. **En papel:** ¿cuánto se gasta en un día de 120? ¿Y en el del pico, sin tope?
2. **En papel:** con un tope de **360**, el día del pico, ¿cuántas tienen propuesta? Atenderlas lleva 3,2 minutos cada una. ¿Cuántos minutos quedan, y cuántas más entran a mano, a 6 minutos?
3. Corré y compará:

   ```sh
   python3 correr.py tope
   ```

4. ¿Con qué topes se atienden 150? ¿Qué se compra al pasar de 450 a 900?
5. Elegí un tope y escribí por qué. Podés probar otro: `python3 correr.py tope 600`.
6. **Escribí el aviso** que ve Elsa cuando se alcanza el tope el día del pico, en cuatro renglones o menos. Comprobá que diga:
   - que se llegó al tope;
   - cuántas quedaron sin propuesta, con el número que corresponde a tu tope;
   - dónde se ven, y que siguen en la cola;
   - qué se hace con ellas y quién puede subir el tope.

   Si tu tope no se alcanza ni con 300, escribilo para el de 450.

Sin correr nada: usá la última salida guardada.

**Para retomar:** guardá el tope y el aviso.

## 7. La fábrica de estufas (20 min)

En papel y **sin ayuda**. Caso ficticio. En una fábrica de estufas el turno tiene 360 minutos para alertas y llegan 90 por día. A mano, cada una lleva 5 minutos. Con el agente, revisar lleva 3 y se rehace una de cada cuatro. Esta es la planilla de sus primeros cuatro días con el agente:

| Día | Esperaban | Entraron | Atendidas | Cerradas sin mirar | Quedan |
| --- | --- | --- | --- | --- | --- |
| 1 | 0 | 90 | 84 | 0 | 6 |
| 2 | 6 | 90 | 84 | 0 | 12 |
| 3 | 12 | 90 | 84 | 0 | 9 |
| 4 | 9 | 90 | 84 | 0 | 15 |

Entregá:

- los minutos por alerta, cuántas entran a mano y cuántas con el agente, y los dos límites;
- qué día no cierra, cuántas alertas faltan y qué se puede decir de ellas;
- alguien escribe: «El agente ahorra tiempo en cada alerta, así que el atraso se va a ir solo». Corregí la frase con números;
- proponen un tope de gasto de 160 créditos por día, y cada propuesta cuesta 2. ¿Cuántas se atienden en un día de 90, si no había ninguna en espera? ¿Cambia algo contra no tener tope?
- una decisión para mañana, con el número que tiene que cambiar y cómo vas a saber si cambió.

**Para retomar:** guardá tu respuesta antes de abrir la solución.

## Salidas guardadas para la vía sin correr nada

Son de corridas reales, hechas el 27 de diciembre de 2026 en macOS con Python 3.14.3, con las cuentas de la solución.

**Parte 3.** Mirala después de hacer la cuenta a mano. `python3 correr.py`:

```text
Turno de 480 minutos, 120 alertas

                  por alerta       entran  hacen falta       sobran
a mano                     6           80          720         -240
con el agente            3,2          150          384           96

Los dos límites
con 120 alertas, revisar cada una puede llevar hasta 2,8 minutos
con 2 minutos de revisión, entran hasta 150 alertas

Si revisar cada una lleva otra cosa
           revisar        por alerta            entran  ¿entran las 120?
                 1               2,2               218                sí
                 2               3,2               150                sí
               2,8                 4               120                sí
                 3               4,2               114                no
               4,8                 6                80                no
                 6               7,2                66                no
```

**Parte 4.** Mirala después de los puntos 1 y 2. `python3 correr.py pico`:

```text
1. Revisar más rápido
300 alertas en 480 minutos: 1,6 para cada una. Rehacer una de cada 5 lleva 1,2. Para revisar quedan 0,4.
Prueba guardada, con 40 propuestas del agente ya investigadas. Ocho estaban mal.
  a 2 minutos cada una: encontró 8 de las 8 malas
  a 0,4 minutos cada una: encontró 3 de las 8 malas

2. Cerrar lo que sobra
        día  esperaban   entraron  atendidas   cerradas     quedan
          1          0        120        120          0          0
          2          0        300        150        150          0
          3          0        120        120          0          0
          4          0        120        120          0          0
          5          0        120        120          0          0
          6          0        120        120          0          0
          7          0        120        120          0          0
La cuenta cierra los siete días.

3. Dejarlo en espera
        día  esperaban   entraron  atendidas   cerradas     quedan
          1          0        120        120          0          0
          2          0        300        150          0        150
          3        150        120        150          0        120
          4        120        120        150          0         90
          5         90        120        150          0         60
          6         60        120        150          0         30
          7         30        120        150          0          0
La cuenta cierra los siete días.
```

**Parte 5.** Mirá cada una después de predecir. `python3 correr.py cola`:

```text
Día 2, con tu regla: entran 150 de 300. El ruido apunta a consultas.

problema  hora   equipo      lugar  si queda en espera    si se cierra lo que sobra
D2-268    04:12  caja        3      se atiende el día 2   atendida
D2-290    05:30  contable    6      se atiende el día 2   atendida
D2-254    03:40  recepcion   30     se atiende el día 2   atendida
D2-127    01:45  consultas   159    se atiende el día 3   cerrada sin mirar

La que más esperó, de los siete días: 2 días (D2-231, consultas).
```

`python3 correr.py cola caja`:

```text
Día 2, con tu regla: entran 150 de 300. El ruido apunta a caja.

problema  hora   equipo      lugar  si queda en espera    si se cierra lo que sobra
D2-268    04:12  caja        183    se atiende el día 3   cerrada sin mirar
D2-290    05:30  contable    186    se atiende el día 3   cerrada sin mirar
D2-254    03:40  recepcion   210    se atiende el día 3   cerrada sin mirar
D2-127    01:45  consultas   244    se atiende el día 3   cerrada sin mirar

La que más esperó, de los siete días: 2 días (D2-169, consultas).
```

**Parte 6.** Mirala después de los puntos 1 y 2. `python3 correr.py tope`:

```text
Día 2: 300 alertas, 3 créditos por propuesta

      tope   gastado  propuestas  con agente    a mano  atendidas    quedan  sin propuesta
       360       360         120         120        16        136       164            164
       450       450         150         150         0        150       150            150
       900       900         300         150         0        150       150              0
«sin propuesta»: de las que quedan, las que el agente no llegó a mirar.
```

> **Fuente:** las lecturas de la parte 1 son de Tsegai y Gao, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es), y de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Los casos, los datos y el laboratorio son propios.
