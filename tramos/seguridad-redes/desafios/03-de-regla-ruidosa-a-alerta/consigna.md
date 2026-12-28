**`semana-2.csv` es para la parte 3.** No lo abras antes: ahí probás tu regla con datos que no usaste para escribirla. Los otros dos archivos los podés abrir desde el principio.

Una regla avisa 26 veces por semana y casi nadie la lee. Medís lo habitual, contás cuánto sirve esa cola, reescribís la regla, la probás con otra semana y escribís la ficha del aviso que importaba.

<!-- con-niveles
**Si hiciste solo las clases esenciales, hay una versión más corta.** La parte 1 usa la clase 11; la 2, la 12, y la 3, la 13. Son para profundizar: podés saltearlas. Hacé la 4, la ficha de V1, que es la del objetivo 4. Te alcanza con bajar `registros.txt`.
-->

- **Ayuda permitida: documentación.** Valen las lecturas de las clases y la documentación de [Suricata 7.0.10](https://docs.suricata.io/en/suricata-7.0.10/rules/index.html), en inglés. El asistente es optativo y entra recién cuando terminaste.
- **Dónde se hace.** En papel o en un archivo de texto. Con Python podés sacar la mediana y leer las tablas, pero no hace falta. No necesitás Suricata ni una máquina virtual.
- **A tu ritmo.** Podés cortar al terminar cualquier parte y no hay límite de intentos.

## El caso

Caso ficticio. Una fábrica de corchos tiene un servidor, `lotes` (`10.93.2.15`), con los lotes, las facturas y los datos de los clientes. Atiende HTTP sin cifrar en los puertos 80 y 8080, y HTTPS en el 8443. Los demás equipos están en `10.93.1.0/24`, con direcciones fijas.

Lo que empieza con `/exportar/` baja una tabla entera. **Solo hay dos permisos:**

| Equipo | Dirección | Puede exportar |
| --- | --- | --- |
| `tablero` | `10.93.1.30` | `/exportar/lotes` |
| `cuentas` | `10.93.1.12` | `/exportar/facturas` |

Todo otro pedido a una ruta que empieza con `/exportar/` está fuera de lo permitido, sea cual sea el equipo, el puerto y el método. `/exportar/clientes` no la puede pedir nadie. Las páginas de ayuda y el buscador los puede usar cualquiera.

La pregunta de la fábrica:

> ¿Algún equipo le pide a `lotes`, por HTTP sin cifrar, una exportación que no tiene permitida?

La regla de hoy:

```text
alert http any any -> 10.93.2.15 any (msg:"Exportación"; flow:established,to_server; http.uri; content:"exportar"; sid:1000050; rev:1;)
```

## Los archivos

- [`semana-1.csv`](semana-1.csv): pedidos a `lotes` del 4 al 10 de octubre de 2027. Están todos los que tienen la palabra `exportar` en el pedido o en la respuesta, y uno cifrado que se supo por el registro del servidor. `caso` dice si alguien lo revisó y era un problema: J1, J2 y J3. Un guion quiere decir que no.
- [`semana-2.csv`](semana-2.csv): lo mismo, del 11 al 17. **No lo abras hasta la parte 3.**
- [`registros.txt`](registros.txt): lo habitual de dos equipos (B), los equipos (E), el calendario (K), el aviso del domingo (V), los pedidos (W) y las conexiones (L) de `tablero`, los pasos que podés dar (P) y a quién llamar (C). Las secciones V a C son para la parte 4, que también usa E y K.

Todas las horas están en UTC.

## Qué hay que hacer

**1. Lo habitual.** Con las secciones B, E y K:

- para `tablero` y para `prensa`, la mediana, el mínimo y el máximo de los MB en los catorce días, de B1 a B14;
- qué quedó fuera de lo habitual el 17, en MB, en destinos y en horas;
- para el desvío, tres cosas: qué cambió, qué explicación habitual hay que descartar y qué registro lo haría;
- hay algo que se repite los catorce días y que nadie anotó como necesario. Qué es, por qué la comparación no lo marca, qué se puede afirmar hoy y qué no.

**2. La cola de hoy.** Con `semana-1.csv` y la regla de hoy:

- los tres números: avisos útiles, avisos inútiles y casos perdidos;
- entre los inútiles, en cuántos la regla **se equivocó**, porque nadie pidió una exportación, y en cuántos **acertó sobre algo permitido**;
- por qué no avisan las filas 22 y 26, y en cuál de las dos eso es un problema.

**3. La regla nueva.** Quien lee la cola tiene lugar para **5 avisos por semana**. Ningún caso que la regla de hoy ve se puede quedar sin ningún aviso. Entregá:

- la regla, o las reglas, completas. Pueden ser varias, y puede haber un límite de avisos;
- lo que predecís para la semana 1: qué filas avisan y los tres números;
- recién entonces abrí `semana-2.csv` y hacé la misma cuenta. **Si no cumple, corregí la regla,** volvé a contar las dos semanas y anotá qué fila te lo mostró;
- el motivo, el alcance y la fecha de revisión del cambio, a seis meses como mucho desde hoy, lunes 18 de octubre de 2027;
- dos cosas que tu regla no va a ver;
- dos pruebas que no estén en los archivos: un pedido que tiene que avisar y uno que no.

**4. La ficha.** Es lunes 18 de octubre, 07:30 UTC. Nadie miró el aviso del domingo a las 23:12 (V1). Escribí su ficha con las ocho partes de la clase 14: observado, no se sabe, equipo, dueño, registros, primer paso, cierra y escala.

- En **observado**, horas, cantidades y hasta cuándo sigue.
- En **registros**, los identificadores.
- En **primer paso**, uno de la sección P, cómo se deshace y qué se interrumpe.
- En **cierra**, algo que se pueda ir a mirar y que no se cumpla solo porque diste el primer paso.
- En **escala**, a quién, a qué interno y qué tiene que pasar.

Al final, una línea aparte: qué hacés con el texto que vino en `http_user_agent`, y con qué registro comprobás lo que dice.

## Qué entregás

Un solo texto con las cuatro partes.<!-- con-niveles  En la versión esencial, solo la 4.-->

## Comprobá tu trabajo

Usá «Compará tu solución», más abajo en esta página. Alcanza sola, sin asistente: trae los números, una regla que cumple, otras que no con la fila que lo muestra y una ficha.

1. **Abrila cuando tengas tu trabajo terminado:** contiene la solución. Si querés que un asistente lo revise, hacelo antes.
2. **Compará una parte por vez.** Va en el mismo orden que la consigna, y dice qué hace falta para que cada objetivo quede en **«logrado»**.
3. **Buscá en tu trabajo el dato que lo muestra** y comprobalo:
   - **Un número:** volvé a contarlo en su archivo.
   - **Tu regla:** anotá qué filas avisan en cada semana y qué condición no cumple cada una de las otras.
   - **Tu ficha:** buscá cada hora y cada cantidad en el renglón que citaste.
4. **Si uno queda en «todavía no»,** corregí esa parte y volvé a comparar. No se promedia.

Está cumplido cuando **los cuatro objetivos quedan en «logrado»** y comprobaste un dato de cada uno.<!-- con-niveles  En la versión esencial cuenta solo el objetivo 4.--> Lo decidís vos.

### Si querés una revisión de tu asistente

Es optativa. Te da pistas, y no decide si lo lograste ni aprueba el tramo. El texto para copiar está en «Pedile una revisión a tu asistente». Usalo con tu trabajo terminado y antes de abrir la solución. Sirve uno gratuito.

<!-- con-niveles
- **Completá la línea «Versión que hice»,** cerca del comienzo del texto, con «esencial» o «completa».
-->
- **Cuando te pida el trabajo,** pegá tus cuatro partes<!-- con-niveles , o solo la 4 en la esencial,--> en un solo mensaje, sin datos personales.
- **Por cada objetivo contesta** «logrado» o «todavía no»<!-- con-niveles  (o «no corresponde», si hiciste la esencial)-->, con un dato concreto. Si falta algo, te da una pista y no la solución. Corregí y volvé a pegar tu trabajo entero.

**Puede equivocarse**, también cuando suena seguro: puede leer mal una regla, decir que la corrió en Suricata sin tenerlo o dar por logrado algo que no lo está. No le creas sin mirar:

- **Si dice que tu regla pierde un caso,** pedile la fila y qué parte de la regla no se cumple. Buscala en el archivo.
- **Si dice que cumple,** pedile los números de fila que avisan en cada semana y comparalos con los tuyos.
- **Si dice que la regla está mal escrita,** pedile qué parte y buscala en la documentación.
- **Si te pide un dato más para la ficha,** fijate si está en lo que pide esta consigna. Si no está, no hace falta.
- Si no coincide con lo que dijo, vale lo que comprobaste. Mostráselo y pedile que revise.
- Si inventa reglas, te da la solución o sigue confundido, empezá un chat nuevo o seguí sin él.

### Con Suricata, si querés

Es optativo. Si tenés la máquina virtual de la clase 12, `suricata -T -S tu-archivo.rules -l una-carpeta` revisa si tu regla se puede leer. No hace falta para cumplir el desafío.

## Si te trabás

- **No sabés qué es «fuera de lo habitual».** Volvé a la [lectura 1 de la clase 11](../../clases/11-linea-de-base/lectura-1.md).
- **No encontrás lo que se repite y nadie anotó.** Compará la nota que está debajo de la sección B con la sección E. Volvé a la [lectura 3 de la clase 11](../../clases/11-linea-de-base/lectura-3.md).
- **Tu regla calla de más.** Tomá la fila que se perdió y buscá qué condición no cumple. Volvé a la [lectura 2 de la clase 12](../../clases/12-regla-ids/lectura-2.md).
- **Siguen siendo más de cinco.** Mirá si varias filas hablan de un mismo caso. Volvé a la [lectura 2 de la clase 13](../../clases/13-bajar-el-ruido/lectura-2.md).
- **No te sale en una sola regla.** Escribí una por cada clase de equipo.
- **La ficha te queda vaga.** Leela preguntándote «¿cuál?», «¿quién?» y «¿cuánto?». Volvé a la [lectura 2 de la clase 14](../../clases/14-alertas-atendibles/lectura-2.md).
- **Pasaron veinte minutos y no avanzás.** Dejalo y volvé otro día, o abrí «Compará tu solución» y leé solo la parte en la que estás.

> **Fuente:** el caso, los registros y las reglas son propios. Que un modelo puede presentar con seguridad algo falso está en [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), sección 2.2, en inglés.
