# Desafío 3 · Convertir una regla ruidosa en una alerta útil

Cubre las clases 11 a 14 y se resuelve con lo visto hasta la 14.

**Si hiciste solo las clases esenciales, hay una versión más corta.** La parte 1 usa la clase 11; la 2, la 12, y la 3, la 13. Son para profundizar: podés saltearlas. Hacé la 4, la ficha de V1. Validá con «esencial».

Una regla avisa 26 veces por semana y casi nadie la lee. Medís lo habitual, contás cuánto sirve esa cola, reescribís la regla, la probás con otra semana y escribís la ficha del aviso que importaba. Validás tu trabajo con un agente o con la solución para comparar. No hace falta esperar a nadie.

- **Ayuda permitida: documentación.** Valen las lecturas de las clases y la documentación de [Suricata 7.0.10](https://docs.suricata.io/en/suricata-7.0.10/rules/index.html), en inglés. El asistente entra recién para validar.
- **Dónde se hace.** En papel o en un archivo de texto. Con Python podés sacar la mediana y leer las tablas, pero no hace falta. No necesitás Suricata ni una máquina virtual.
- **Cuánto lleva.** Entre dos horas y media y tres horas. Es una estimación: todavía no la medimos. Podés cortar al terminar cualquier parte y no hay límite de intentos.
- **No bloquea nada.** Podés seguir con la clase 15 o con el proyecto aunque no lo hayas terminado.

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
- [`registros.txt`](registros.txt): lo habitual de dos equipos (B), los equipos (E), el calendario (K), el aviso del domingo (V), los pedidos (W) y las conexiones (L) de `tablero`, los pasos que podés dar (P) y a quién llamar (C). Las secciones V a C son para la parte 4.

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

## Qué tenés que lograr

1. **Lo habitual está bien medido y no lo tomás por permiso** (parte 1).
2. **Sabés cuánto sirve la cola de hoy** y de dónde sale el ruido (parte 2).
3. **La regla nueva cumple en las dos semanas,** se puede cargar tal como está escrita, y decís qué deja de ver (parte 3).
4. **Otra persona puede seguir la ficha sin adivinar,** y no afirmás más de lo que muestran los registros (parte 4).

## Qué entregás

Un solo texto con las cuatro partes.

## Validá tu trabajo

### Con un agente

1. Abrí [`validador.md`](validador.md) y copiá el texto entero. En GitHub, usá el botón *Copy raw file*. **Hacelo cuando tengas tu trabajo terminado:** adentro están los resultados.
2. Pegalo en el asistente que uses. Completá al comienzo la línea «Versión que hice». Sirve uno gratuito. Cuando te pida el trabajo, pegá tus cuatro partes, sin datos personales.
3. Por cada objetivo contesta **«logrado»** o **«todavía no»** (o **«no corresponde»**, si hiciste la esencial), con un dato concreto. Si falta algo, te da una pista y no la solución. Corregí y volvé a pegar tu trabajo entero.

**El agente puede equivocarse**, también cuando suena seguro: puede leer mal una regla, decir que la corrió en Suricata sin tenerlo o aprobar de más. No le creas sin mirar:

- **Si dice que tu regla pierde un caso,** pedile la fila y qué parte de la regla no se cumple. Buscala en el archivo.
- **Si dice que cumple,** pedile los números de fila que avisan en cada semana y comparalos con los tuyos.
- **Si dice que la regla está mal escrita,** pedile qué parte y buscala en la documentación.
- **Si te pide un dato más para la ficha,** fijate si está en lo que pide esta consigna. Si no está, no hace falta.
- Si no coincide con lo que dijo, vale lo que comprobaste. Mostráselo y pedile que revise.
- Si inventa reglas, te da la solución o sigue confundido, empezá un chat nuevo o validate sin agente.

### Sin un agente

Usá [`comparar.md`](comparar.md). Trae los números, una regla que cumple, otras que no con la fila que lo muestra y una ficha. Alcanza para cerrar el desafío. Abrilo cuando tengas tu trabajo terminado.

### Optativo: con Suricata

Si tenés la máquina virtual de la clase 12, `suricata -T -S tu-archivo.rules -l una-carpeta` revisa si tu regla se puede leer. No hace falta para cerrar el desafío.

## Cuándo está cumplido

Lo decidís vos. Está cumplido cuando **los cuatro objetivos quedan en «logrado»** y tenés, para cada uno, el dato concreto que lo muestra y que comprobaste. No se promedia: si uno queda en «todavía no», corregí y volvé a validar. En la versión esencial, lo que quedó como «no corresponde» no cuenta.

## Si te trabás

- **No sabés qué es «fuera de lo habitual».** Volvé a la [lectura 1 de la clase 11](../../clases/11-linea-de-base/lectura-1.md).
- **No encontrás lo que se repite y nadie anotó.** Compará la nota que está debajo de la sección B con la sección E. Volvé a la [lectura 3 de la clase 11](../../clases/11-linea-de-base/lectura-3.md).
- **Tu regla calla de más.** Tomá la fila que se perdió y buscá qué condición no cumple. Volvé a la [lectura 2 de la clase 12](../../clases/12-regla-ids/lectura-2.md).
- **Siguen siendo más de cinco.** Mirá si varias filas hablan de un mismo caso. Volvé a la [lectura 2 de la clase 13](../../clases/13-bajar-el-ruido/lectura-2.md).
- **No te sale en una sola regla.** Escribí una por cada clase de equipo.
- **La ficha te queda vaga.** Leela preguntándote «¿cuál?», «¿quién?» y «¿cuánto?». Volvé a la [lectura 2 de la clase 14](../../clases/14-alertas-atendibles/lectura-2.md).
- **Pasaron veinte minutos y no avanzás.** Dejalo y volvé otro día, o abrí `comparar.md` y leé solo la primera parte.

> **Fuente:** el caso, los registros y las reglas son propios. Que un modelo puede presentar con seguridad algo falso está en [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), sección 2.2, en inglés.
