# Cuatro casos y treinta mensajes

La práctica suma 210 minutos en seis partes. Podés cortar al terminar cualquiera: «Para retomar» dice qué guardar. **Si la hacés en dos sesiones, cortá al final de la parte 3.**

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, el README del laboratorio y las páginas enlazadas. Sirve para buscar cómo se usa algo, no para que te den el resultado. En la parte 6, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia.

Necesitás Python 3.9 o posterior. No se instala nada más. Los programas leen archivos de texto: no usan la red ni miran tu computadora. Si no podés correrlos, abrí los textos con un editor en la carpeta `textos/` del laboratorio, sin adelantarte, y corregite con la solución.

**Si algo falla, no sigas con el paso siguiente.** Anotá el comando y el mensaje, y mirá «Si algo falla» en el README.

## La radio

**Caso ficticio.** En la Radio Comunitaria Totoral trabajan tres personas y un agente de IA, que es un programa que usa un modelo para decidir y dar pasos por su cuenta.

| Quién | Qué hace |
| --- | --- |
| Marta Quiroga (`marta`) | Dirige la radio y conduce un programa |
| Iván Sosa (`ivan`) | Se ocupa de los sistemas y de las cuentas |
| Lucía Ferreyra (`lucia`) | Atiende al público |
| `asistente-programacion` | El agente que arma la grilla y ordena los archivos de emisión |

La radio guarda una lista de oyentes, con nombre y teléfono. Tiene un cuaderno donde se anotan los trabajos antes de hacerlos. A vos te toca escribir las declaraciones y llevar la bitácora.

## 1. Tres lecturas en inglés (25 min)

1. **NIST.** En la [SP 800-61r3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf), leé los renglones **RS.MA-01**, **RS.MA-02** y **RS.MA-03**, en las páginas 27 y 28, y **RS.AN-06**, en la 29. Son los números impresos al pie. R es una recomendación, C algo para considerar y N una nota.
2. **NCSC británico.** En [Plan: Your cyber incident response processes](https://www.ncsc.gov.uk/collection/incident-management/cyber-incident-response-processes), abrí «Triage» y leé «Severity matrix». Después abrí «Escalation» y leé «Authorities».
3. **PagerDuty.** En [Different Roles](https://github.com/PagerDuty/incident-response-docs/blob/master/docs/before/different_roles.md), leé «Flexible Structure», «Incident Commander» y «Scribe».
4. Contestá con tus palabras y copiá la frase corta en la que te apoyás:
   - Según RS.MA-02, ¿qué se comprueba primero y qué se estima después?
   - En la tabla del NCSC, ¿en qué se diferencian *High* y *Critical* cuando hay datos personales?
   - ¿Qué hay que prever si la persona que autoriza un corte no está?
   - Según PagerDuty, ¿quién hace los arreglos? ¿Qué anota *Scribe*?
   - Según RS.AN-06, ¿por qué no puede leer la bitácora cualquiera?

Si una página no abre, seguí con las otras y anotá cuál faltó.

**Para retomar:** guardá las respuestas.

## 2. Tu tabla, sin ver los casos (25 min)

1. Conseguí el laboratorio, si no lo tenés: [descargá el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo. Abrí la terminal, la ventana donde se escriben comandos, y entrá en su carpeta con `cd`:

   ```sh
   cd ciberseguridad-main/tramos/respuesta-incidentes/labs/01-declarar-y-anotar
   python3 --version
   python3 radio.py preparar
   ```

   `python3 --version` tiene que mostrar 3.9 o un número mayor. `preparar` crea `trabajo/`, con los archivos para completar. En Windows, el comando puede ser `py` en lugar de `python3`; no lo probamos ahí.
2. Releé la tabla de la radio, la de personas. Pensá qué la frena, qué datos tiene y qué cuentas importan.
3. Abrí `trabajo/tabla.txt` con un editor de texto y completá los tres niveles: `alto`, `medio` y `bajo`. Cada uno lleva:
   - una fila o más, con algo **que se pueda ir a mirar**. Para sumar filas, escribí `alto-2`, `medio-2`;
   - `se suma`: a quién;
   - `corte`: quién puede autorizarlo, y quién si esa persona no contesta o el caso la toca;
   - `revisar`: los minutos como mucho entre dos controles, en cifras.
4. Leé cada fila y preguntate si dos personas con los mismos datos contestarían lo mismo. Cambiá «grave», «importante» o «raro» por algo que se vea.
5. Comprobá la forma y mirá la tabla de la radio:

   ```sh
   python3 revisar.py tabla
   python3 radio.py tabla
   ```

   Un renglón que empieza con `FALLA` hay que arreglarlo. Uno que empieza con `mirá` es una pregunta para vos, y puede quedar.
6. Compará y anotá algo que esa tabla mira y la tuya no, y al revés. Podés tomar una fila si te convence. En la parte 3 usás **la tuya**.

**Para retomar:** guardá `trabajo/`.

## 3. Cuatro casos en tres momentos (60 min)

Las horas de los casos ya están en UTC.

1. Mostrá el primer momento de los cuatro casos:

   ```sh
   python3 radio.py momento 1
   ```

   La primera vez guarda una copia de tu tabla, para que después veas qué pensabas antes.
2. En `trabajo/declaraciones.txt` hay un bloque por caso y momento. En cada uno:
   - preguntate primero si hay algo que lo explique, **anotado antes de que pasara**;
   - `estado`: `abierto`, `cerrado` o `no es incidente`. Si no es un incidente, alcanza con `se sabe` y `estado`;
   - `se sabe`: solo lo que dice el caso;
   - `desde`: una hora, como `11:32`, o `no se sabe`;
   - `nivel` y `fila`: los de tu tabla;
   - `dirige`: un solo nombre;
   - `proximo control`: una hora, sin pasarte de los minutos de tu tabla;
   - `para cerrar`: algo que se pueda comprobar.
3. **Predecí** cuál va a subir, cuál va a bajar y en cuál va a tener que cambiar quien dirige. Después seguí con los otros dos momentos, de a uno:

   ```sh
   python3 radio.py momento 2
   python3 radio.py momento 3
   ```

   No cambies las declaraciones anteriores: valen para lo que se sabía a esa hora.
4. Comprobá:

   ```sh
   python3 revisar.py declaraciones
   python3 revisar.py filas
   ```

   El segundo junta los momentos que citan la misma fila. Leelos de corrido: **¿tienen lo mismo afectado?** Si dos cosas parecidas quedaron en niveles distintos, encontrá qué las separa o corregí una.
5. Si te faltó una fila, agregala, anotá la fecha y el motivo, y volvé a pasar los cuatro casos por la tabla nueva. No se cambia para un caso solo.

**Para retomar:** guardá `trabajo/` y tu predicción. **Se puede cortar acá.** Lo que sigue es otro caso.

## 4. Del chat a la bitácora (60 min)

Es el jueves 10 de junio de 2027. El chat muestra la hora de la radio, que es **UTC−3**: para pasar a UTC se suman tres horas. La radio usa **su** tabla, la de `python3 radio.py tabla`.

1. Antes de empezar, decidí dónde guardarías esta bitácora y por qué. La cuenta sospechosa va a ser `oyentes`, la del correo que se usa en la computadora de recepción. Las opciones son: un archivo en esa computadora, un correo a la cuenta `oyentes`, un cuaderno de papel, o la computadora de Iván con copia a Marta. Más de una sirve.
2. Mostrá los primeros diez mensajes:

   ```sh
   python3 radio.py chat 1
   ```

3. Pasalos a `trabajo/bitacora.csv` **antes de pedir los siguientes**. Es un archivo de texto con una entrada por renglón y las columnas separadas por comas. Si un texto lleva una coma, va entre comillas dobles. Por ejemplo, para otro caso:

   ```text
   1,2027-06-09T20:10:00Z,2027-06-09T20:12:00Z,lucia,decision,"Cerrar la puerta de atrás, con llave",Quedó abierta anoche,m02,
   ```

   - `hora_anotado` es la hora del mensaje que te lo contó. Si citás varios, la del último.
   - `evidencia` son los mensajes: `m04`, o `m06 m07` separados por un espacio.
   - Una cosa por entrada. Lo que no hace al caso no va: no todos los mensajes tienen su entrada.
   - Para el nivel, una `decision` que lo diga con su fila: `Nivel bajo, por bajo-1`.
   - Para quién dirige, una `decision` con la palabra y el nombre seguidos: `Dirige lucia`. Puede ir en la misma entrada que el nivel.
   - Escribí en UTC también las horas que van adentro de `que`.
4. Seguí con los otros dos, de a uno:

   ```sh
   python3 radio.py chat 2
   python3 radio.py chat 3
   ```

   Hay cuatro trampas: una acción anunciada que nadie hizo, un hecho contado media hora más tarde, una decisión sin motivo y dos mensajes que se contradicen. Si una entrada tuya quedó mal, **no la toques**: agregá otra al final, con su número en `corrige`. La nueva reemplaza entera a la otra: repetí en ella lo que seguía bien, como el nivel y quién dirige. Hacé lo mismo con la pregunta que un mensaje conteste.
5. **Predecí** cuáles de las cuatro resolviste bien. Después comprobá:

   ```sh
   python3 revisar.py bitacora
   ```

   Mira que en todo momento dirija una sola persona, que cada nivel cite su fila, que los mensajes existan y que toda corrección apunte a una entrada anterior. No lee si tus frases cuentan bien lo que pasó.

   Acá sí podés arreglar un error de forma, como una hora sin pasar a UTC: todavía estás aprendiendo a escribirla. En un incidente real, también eso se corrige con otra entrada.

**Para retomar:** guardá `trabajo/bitacora.csv`.

## 5. Con el chat cerrado (20 min)

1. Cerrá el chat, borrá lo que quede en la terminal y corré:

   ```sh
   python3 radio.py cerrar
   ```

2. Contestá las ocho preguntas en `trabajo/respuestas.txt`, **solo con la bitácora**. En `entradas` van los números de donde sale cada respuesta. Si la bitácora dice que algo no se sabe o no consta, esa es la respuesta. Si no dice nada, poné `falta`, aunque te acuerdes.
3. **Predecí** cuántas vas a poder contestar y comprobá:

   ```sh
   python3 revisar.py respuestas
   ```

4. Lo que no pudiste contestar faltaba en la bitácora: eso es el resultado de esta parte. Volvé al chat, agregá la entrada **al final**, con la hora en que la agregás, y contestá de nuevo. Usá cualquier hora del 10 de junio posterior a la última entrada.

**Para retomar:** guardá los números de las que faltaban.

## 6. Los viajes al hospital (20 min)

En papel y **sin ayuda**. Caso ficticio.

En una cooperativa de remises, los viajes se despachan desde una computadora. Trabajan Olga, que preside la cooperativa; Raúl, que mantiene los sistemas; y Nina, que atiende la central. Su tabla:

| Fila | Qué está afectado | Se revisa |
| --- | --- | --- |
| alto-1 | No se pueden despachar viajes, y no se sabe cuándo se vuelve | Cada 20 minutos |
| medio-1 | Se cobra mal, o alguien cambió un precio sin que nadie lo pidiera | Cada hora |
| bajo-1 | Algo anda mal, sin frenar viajes ni tocar plata | Cada 4 horas |

Los cortes los autoriza Olga. Si no puede, quien dirige.

**A las 14:00 UTC** llega este caso: Nina vio a las 13:40 que los viajes al hospital salen a mitad de precio. El registro dice que el precio lo cambió la cuenta `olga`. Olga está en la oficina y dice que no fue. No hay ningún trabajo anotado. Los viajes se despachan sin problemas. Raúl está de viaje, llega a las 17:00 y atiende el teléfono.

**A.** Escribí la declaración de las 14:00, con sus seis datos.

**B.** La bitácora ya tiene dos entradas: la 1, un hecho de las 13:40, dice «El precio del hospital está mal desde las 13:40»; la 2 es tu declaración. Pasá estos seis mensajes a entradas, desde la 3. La cooperativa está en UTC−3.

```text
r1 11:02 nina: Cerré la sesión de `olga`.
r2 11:04 raul: Vuelvo a poner el precio de siempre.
r3 11:20 nina: Un chofer trajo el recibo de las 10:30, hora de acá: ya había cobrado la mitad.
r4 11:25 nina: El hospital sigue a mitad de precio.
r5 11:31 raul: Se me cortó la conexión y no llegué a cambiarlo. Ahora sí: recién lo cambié.
r6 11:33 nina: Lo veo bien en la pantalla.
```

**C.** Escribí dos cosas que esta bitácora no permite afirmar.

**Para retomar:** guardá las tres respuestas antes de abrir la solución.
