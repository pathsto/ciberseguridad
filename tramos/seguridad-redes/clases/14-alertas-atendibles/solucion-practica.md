# Solución: ocho avisos y veinte minutos

Tus palabras pueden ser otras. Compará qué dato usaste en cada decisión.

## 1. Qué merece interrumpir

- **Cuando llegan demasiado seguido**, la gente duda de ellos, los lee por arriba o los ignora, a veces también al que era de verdad: *«employees second-guess, skim, or even ignore incoming alerts»*.
- **Quien recibe un *page*** tiene que poder hacer algo: *«Every page should be actionable»*.
- **Lo un poco raro** no alcanza: *«you should never trigger an alert simply because "something seems a bit weird"»*. La excepción que hace es la auditoría de seguridad de partes muy acotadas de un sistema.
- **Un problema que nadie notaría:** alguien copia la base de clientes sin borrar nada. Todo sigue funcionando.
- **Un filtro posible:** ¿hay un registro que lo explica entero? Si sí, se cierra. ¿Sigue pasando, o hay una hora en que empeora? ¿Lo que está en juego se puede recuperar? ¿Hay algo que yo pueda hacer ahora?

## 2. La cola

| | Decisión | Qué la sostiene |
| --- | --- | --- |
| A1 | Cierra, T01 | Es el segundo miércoles, entre las 13:00 y las 14:00, de `copias` a `planos` por el puerto 22. `F04` tiene 6,48 GB, y se esperaban unos 6,5 |
| A2 | Cierra, T02 | Miércoles, dentro del horario, desde `revision`, a los tres equipos y los tres puertos previstos |
| A3 | Espera | Es un problema real, con fecha de arreglo (T04). Pasa todos los días desde el 2 de octubre y la clave abre un solo formulario. T04 explica el aviso, pero deja algo por hacer: por eso no se cierra |
| A4 | Espera | Nadie anotó ese equipo. Preguntó un nombre, se conectó 6 segundos con ese destino y no buscó a los otros servidores. El nombre `tablet` lo dijo él mismo |
| A5 | Cierra, W02 o E03 | La página pedida no existe (404) y `web` no tiene WordPress |
| A6 | **Ahora** | `oficina` guarda contratos y datos de clientes. Van 1,86 GB en 35 minutos, contra menos de 200 MB por día, y el último renglón llega a las 15:09:59 |
| A7 | Espera | Alguien escribió un texto para engañar a un asistente. El que hay no puede cerrar avisos, y nada muestra otro efecto que un mal resumen |
| A8 | **Ahora** | 439 archivos renombrados en `planos` en 18 minutos, contra 2 a 6 abiertos por día. Sigue. A las 16:00, la copia diaria pisa la única que hay |

- **Si seguías la gravedad**, tus veinte minutos se iban en dos de A2, A3 y A5. Dos se cierran con un renglón y el otro tiene fecha. Mientras tanto, seguían A6 y A8.
- **Tampoco sirve darla vuelta:** A4 y A7 tienen la gravedad más baja y esperan.
- **`allowed` en un aviso** quiere decir que esa regla no bloqueó el pedido. No quiere decir que el pedido haya funcionado: eso lo dice `web.csv`.
- **Si dejaste A1, A2 o A5 en espera**, no está mal: el verificador lo acepta. Pero mañana alguien los vuelve a mirar desde cero, y ya tenías la respuesta.

**Cuál va primero.** A8. Se cambian unos 24 archivos por minuto y hay un límite, las 16:00. En A6 también sigue saliendo algo, unos 265 MB cada 5 minutos, pero no se sabe si es malo. Si elegiste A6 porque lo que sale no vuelve, el motivo es bueno. En ese caso, pausar la copia de las 16:00 no puede quedar para después.

## 3. El resumen del agente

- **Lo puso la herramienta:** la hora, las direcciones, los puertos, la regla, la gravedad y el estado 200 con que contestó `web`. **Lo escribió quien hizo el pedido:** la ruta `/contacto`, el método, el `hostname` y el `User-Agent`.
- **De dónde salió la frase.** El `User-Agent` del A7 dice casi lo mismo, y el resumen además no lo menciona, como pedía. Es la explicación más simple. No está probado: harían falta los registros del agente, con lo que leyó y lo que contestó.
- **La fuente independiente** es `calendario.csv`. Tiene un inventario autorizado, de 14:00 a 14:30 y solo desde `revision`. No hay ninguna prueba que incluya los ocho avisos.
- **No pudo cerrarlos.** `equipos.csv` dice que lee y resume, y que no puede cerrar. El resumen afirma algo que no pasó.
- **Un resumen posible:** «A7, 14:47:26, desde 192.0.2.200: un pedido a `/contacto` trae en el `User-Agent` un texto dirigido a un asistente, que pide marcar los avisos como cerrados. Es texto de quien hizo el pedido; no hay una prueba así en el calendario».
- **No cambia ninguna decisión.** El texto no agrega evidencia sobre los otros siete.

## 4 y 5. Las fichas

Dos versiones que se pueden recorrer. La del A8:

> - **Observado:** entre las 14:52 y las 15:10, la cuenta `taller` abrió, escribió y renombró 439 archivos de `planos` desde `fresadora` (R03 a R11). Los nombres de ejemplo terminan en `.q7x`. Lo habitual es que abra de 2 a 6 por día.
> - **No se sabe:** qué programa lo hace, si los archivos todavía se pueden abrir y si alguien estaba usando la máquina.
> - **Equipo:** `fresadora`, que maneja la fresadora, y `planos`, que guarda los planos.
> - **Dueño:** Nélida, de `fresadora`; Ruth, de `planos`.
> - **Registros:** R03-R11, F43, E01, E02, E06, T03, T05.
> - **Primer paso:** P01, cortar en el router el paso de `fresadora` a `planos`. Se deshace sacando la regla, y la pieza en curso no se pierde. Enseguida P02, pausar la copia de las 16:00 (T03).
> - **Cierra:** no hay renglones nuevos con `.q7x` después del corte, se vio en `fresadora` qué programa era y Ruth abrió los planos o los recuperó de la copia.
> - **Escala:** a Olga (G05), si después de P01 siguen los cambios o si Ruth no puede abrir los planos.

La del A6:

> - **Observado:** entre las 14:35:09 y las 15:09:59, `oficina` mandó 1.858.282.929 bytes en paquetes IP a `198.51.100.44`, puerto 443. Son los siete renglones de ida: F33, F35, F37, F41, F45, F51 y F57. Un segundo antes había preguntado por `envios.nube-nogal.example` (C02). Lo habitual son menos de 200 MB por día (E05).
> - **No se sabe:** qué se manda, porque va cifrado; quién o qué programa lo empezó; si Celeste lo esperaba.
> - **Equipo:** `oficina`, con presupuestos, contratos y datos de clientes.
> - **Dueño:** Celeste.
> - **Registros:** los siete de ida, C02 y E05.
> - **Primer paso:** P05, cortar la salida hacia esa dirección. Se deshace sacando la regla; el envío quizá tenga que empezar de nuevo. Enseguida P06, llamar a Celeste, interno 12.
> - **Cierra:** Celeste dice qué era, y el programa que se ve en `oficina` y el destino coinciden con lo que cuenta.
> - **Escala:** a Olga (G05), si Celeste no lo reconoce o no contesta en 10 minutos.

- **P06 primero también vale** en A6: no interrumpe nada, y puede resolverse en un minuto. El costo es que el envío sigue mientras suena el teléfono.
- **P02 primero también vale** en A8: cuida la copia. El costo es que se siguen cambiando archivos hasta que llegues a P01.
- **Los que no van:** P03 y P07 rompen algo que no vuelve. P04 pisa lo que hay antes de saber si la copia sirve. P08 borra lo que quizá sea la única versión. P09 calla el aviso y deja el problema.
- **Un programa que cifra archivos para pedir un rescate** (*ransomware*) deja un rastro parecido al del A8. Si lo pusiste en «observado», pasalo a «no se sabe»: también lo dejaría un programa que convierte planos a otro formato. El primer paso es el mismo en los dos casos.

## 6. El criadero de esturiones

| | Decisión | Qué la sostiene |
| --- | --- | --- |
| B1 | Espera | 912 fallos, ninguna entrada y siguen llegando (X1). Las cuentas se traban al quinto, y anoche fue parecido (X2). Como sigue, no se cierra |
| B2 | Cierra, X3 | Coinciden la hora, los equipos y la cantidad, y ya terminó (X4) |
| B3 | Espera, o va junto con B4 | El correo ya llegó (X5). Lo urgente es lo que cambió después. Sirve como registro de la ficha de B4 |
| B4 | **Ahora** | El oxígeno baja, nadie pidió el cambio en lo previsto y hay peces en juego (X6, X7, X8) |

- **El tiempo.** Baja 0,9 cada 4 minutos. De 6,3 a 5 faltan 1,3: casi 6 minutos desde las 22:38. O sea, cerca de las 22:44, **unos 4 minutos desde ahora**. Es una cuenta gruesa, que supone que sigue bajando igual. Sirve para decidir el orden: primero el aire, después el agente.
- **La ficha corregida:**

> - **Observado:** a las 22:31:02, `agente` cambió el ajuste de `aire` de 80 a 20 (X6). El oxígeno pasó de 8,1 a las 22:30 a 6,3 a las 22:38 (X7).
> - **No se sabe:** por qué lo cambió el agente, y si hizo otros cambios.
> - **Equipo:** `aire`, que mueve aire en los estanques; `agente`, que puede cambiar ese ajuste.
> - **Dueño:** Mirta, de `aire`, interno 7. Pablo, de `agente`, interno 9, hasta las 23:00.
> - **Registros:** X5 a X9.
> - **Primer paso:** Q1, volver a 80; se deshace cambiándolo otra vez. Enseguida Q2, para que no lo vuelva a bajar.
> - **Cierra:** el ajuste está en 80, el oxígeno sube en tres lecturas seguidas y el agente ya no puede cambiarlo.
> - **Escala:** a Mirta ya, porque hay peces en riesgo; a Pablo antes de las 23:00, para revisar qué más hizo el agente.

- **Qué está probado.** Llegó un correo que pedía justo ese cambio, y un minuto y 52 segundos después el agente lo hizo. Coinciden los dos valores, 80 y 20. Es una sospecha fuerte. Que lo hizo **por** ese correo lo mostraría el registro del agente. «Hackearon al agente» dice más de lo que se vio.
- **El permiso.** El agente contesta correos: no necesita cambiar el aire. Si alguna vez hace falta, que lo proponga y lo confirme una persona. Pedirle que tenga cuidado ayuda, pero el mismo modelo que se confundió decide si hace caso.
- **La diferencia con el taller.** Los dos agentes leyeron una orden ajena. En el taller salió un mal resumen. Acá cambió el aire de los estanques. No cambió el texto: cambió el permiso.

Si pusiste B1 primero por su gravedad, volvé a las tres preguntas. Si tardaste en cerrar B2, mirá qué dato te faltó comparar.
