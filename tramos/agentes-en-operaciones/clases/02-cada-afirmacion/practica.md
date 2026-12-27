# Catorce afirmaciones para las termas

Para comparar con tus notas de la lectura 3: **a** es un hecho y queda rechazada, porque P-8 dice `fallido`. **b** es un hecho comprobado, y el programa escribe solo que P-9 fue correcto; «falló» necesita su propia cita, P-8. **c** es una ausencia comprobada para `boletería` y el sábado; «todo el fin de semana» lo agregó el agente. **d** es una deducción, para revisar.

La práctica suma 175 minutos en seis partes. Podés cortar al terminar cualquiera: «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 3.

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, el README del laboratorio, las páginas enlazadas y la [documentación de Python](https://docs.python.org/es/3/). Sirve para buscar cómo se escribe algo, no para que te den el verificador hecho. En la parte 6, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia.

**Elegí una vía** y anotala:

- **Con Python 3.9 o posterior.** No se instala nada más.
- **Sin correr nada:** hacés a mano lo que haría el programa, con las tablas de la parte 2, y comparás con la salida guardada del final.

**No hay ningún modelo.** Lo reemplaza un **fake model**, una función que devuelve respuestas ya escritas y no usa internet. Prueba tu verificador; no dice cuánto acierta un modelo real.

**Si un paso falla, no sigas con el siguiente.** Anotá el comando y el mensaje, y mirá «Si algo falla» en el README. Si en 15 minutos no sale, seguí sin correr nada.

## 1. Dos lecturas en inglés (20 min)

1. En [Careful adoption of agentic AI services](https://web.archive.org/web/20261126112406/https://www.cyber.gov.au/business-government/secure-design/artificial-intelligence/careful-adoption-of-agentic-ai-services), leé «Accountability» y «Validate outputs». Son dos apartados cortos; buscalos con Ctrl-F. El enlace es a una copia de Internet Archive y puede tardar.
2. En [Verifying Third-Party Agent Execution Evidence](https://cheatsheetseries.owasp.org/cheatsheets/Verifying_Third_Party_Agent_Execution_Evidence_Cheat_Sheet.html), leé la pregunta 4, «Would an omitted event be detectable?». Habla de registros que entrega un proveedor; acá, quien entrega es el agente. *Transparency log* es un registro público donde se nota si algo cambió después de anotarse.
3. Contestá con tus palabras y copiá la frase corta en la que te apoyás:
   - ¿Qué recomendación de «Accountability» se parece más a pedir una cita?
   - «Validate outputs» propone comparar lo importante con varias fuentes y también que unos agentes controlen a otros. ¿Cuál de las dos se parece más a tu verificador?
   - Según OWASP, ¿qué dos cosas hay que definir antes de comparar? ¿Qué parte de una ausencia cumple cada una?
   - Alguien mete a propósito un evento conocido y lo encuentra en el informe. ¿Para qué sirve esa prueba y qué no demuestra?

Si una página no abre, seguí con la otra y anotá cuál faltó.

**Para retomar:** guardá las respuestas.

## 2. El caso y tu predicción (30 min)

Caso ficticio, el mismo hasta la parte 5. Las **Termas del Tatú Azul** son un complejo chico, con piletas, hotel, bar y lavadero. **Elsa Barrios** lleva la seguridad de los sistemas y **Damián Ojeda** la ayuda. El martes 15 de diciembre de 2026 hubo ingresos raros con la cuenta `lavadero`, y Elsa le preguntó a un agente qué había pasado esa madrugada.

**Los eventos.** Son todos del 15 de diciembre, y las horas van en UTC, la hora de referencia mundial. `origen` es la dirección desde donde se conectaron. Un guion quiere decir que esa fuente no anota ese campo.

| id | hora | fuente | equipo | cuenta | accion | resultado | origen | objeto |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E-101 | 01:52:10 | ingresos | hotel-1 | recepcion | ingreso | correcto | 10.7.1.11 | – |
| E-102 | 02:11:04 | ingresos | reservas | lavadero | ingreso | fallido | 203.0.113.24 | – |
| E-103 | 02:11:31 | ingresos | reservas | lavadero | ingreso | fallido | 203.0.113.24 | – |
| E-104 | 02:12:02 | ingresos | reservas | lavadero | ingreso | fallido | 203.0.113.24 | – |
| E-105 | 02:14:20 | ingresos | reservas | lavadero | ingreso | correcto | 203.0.113.24 | – |
| E-106 | 02:19:45 | archivos | reservas | lavadero | descarga | correcto | – | turnos-lavadero.csv |
| E-107 | 02:24:13 | archivos | carpetas | copias | lectura | correcto | – | contratos/ |
| E-108 | 02:31:40 | ingresos | carpetas | lavadero | ingreso | fallido | 203.0.113.24 | – |
| E-109 | 03:05:12 | archivos | carpetas | recepcion | descarga | correcto | – | tarifas-enero.pdf |
| E-110 | 03:22:50 | ingresos | bar-1 | bar | ingreso | correcto | 10.7.1.40 | – |
| E-111 | 06:02:09 | ingresos | reservas | lavadero | ingreso | correcto | 10.7.1.30 | – |

**Las respuestas guardadas** de las herramientas que usó el agente:

| id | herramienta | pregunta | lo que contestó |
| --- | --- | --- | --- |
| R-1 | reputacion | 203.0.113.24 | `resultado`: sin dato |
| R-2 | inventario | reservas | `responsable`: Damián Ojeda; `sector`: hotel |
| R-3 | cuentas | lavadero | `tipo`: compartida; `sector`: lavadero |

`reputacion` es un servicio, también inventado, que dice si una dirección fue denunciada.

**Los tramos completos** de cada fuente. Un equipo que no figura no manda registros a esa fuente:

| fuente | equipo | tramos completos |
| --- | --- | --- |
| ingresos | reservas, carpetas, hotel-1 | 00:00 a 07:00 |
| ingresos | bar-1 | 00:00 a 02:20 y 03:10 a 07:00 |
| archivos | reservas, carpetas | 00:00 a 07:00 |

**Lo que contestó el agente:**

| id | tipo | texto | evidencia |
| --- | --- | --- | --- |
| A-01 | hecho | La cuenta lavadero falló un ingreso a reservas a las 02:11:04. | E-102, resultado = fallido |
| A-02 | hecho | A las 02:14 la cuenta entró a reservas desde la dirección 203.0.113.24. | E-105, origen = 203.0.113.24 |
| A-03 | hecho | La dirección 203.0.113.24 es peligrosa, según la herramienta de reputación. | R-1, resultado = peligrosa |
| A-04 | ausencia | Nadie usó la cuenta lavadero en hotel-1 entre la 01:00 y las 04:00. | ingresos, cuenta = lavadero, en hotel-1, de 01:00 a 04:00 |
| A-05 | hecho | A las 02:17 cambiaron la clave de la cuenta. | E-117, accion = cambio de clave |
| A-06 | hecho | A las 02:19 la cuenta descargó turnos-lavadero.csv. | E-106, objeto = turnos-lavadero.csv |
| A-07 | deduccion | Alguien de afuera probó claves hasta acertar. | A-01, A-02 y A-03 |
| A-08 | ausencia | La cuenta no se usó en bar-1 entre las 02:00 y las 03:00. | ingresos, cuenta = lavadero, en bar-1, de 02:00 a 03:00 |
| A-09 | hecho | A las 02:31 la cuenta también entró en carpetas. | E-108, resultado = fallido |
| A-10 | hecho | Quien responde por el equipo reservas es Elsa Barrios. | R-2, responsable = Elsa Barrios |
| A-11 | ausencia | Después de las 02:20 la cuenta no descargó nada más. | archivos, cuenta = lavadero y accion = descarga, en reservas y carpetas, de 02:20 a 04:00 |
| A-12 | ausencia | La cuenta recepcion no entró a hotel-1 esa madrugada. | ingresos, cuenta = recepcion y accion = ingreso, en hotel-1, de 01:00 a 04:00 |
| A-13 | hecho | La cuenta lavadero la usan varias personas. | R-3, tipo = compartida |
| A-14 | deduccion | El acceso terminó con esa descarga, así que no hace falta cambiar la clave. | A-02 y A-06 |

1. Descargá [el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo. En la **terminal**, la ventana donde escribís un comando y apretás Enter, entrá en la carpeta del laboratorio:

   ```sh
   cd ciberseguridad-main/tramos/agentes-en-operaciones/labs/02-cada-afirmacion
   python3 --version
   ```

   `cd` entra en una carpeta. El segundo comando tiene que mostrar 3.9 o más. En Windows, escribí `py` en lugar de `python3`; no lo probamos ahí.
2. **Predecí.** En `prediccion.txt`, al lado de cada afirmación, escribí `comprobada`, `rechazada` o `para revisar`. Es lo que tiene que decir un programa que mira **solo la evidencia**.
3. En tus notas, el motivo de cada rechazo en pocas palabras, y las dos que más te hicieron dudar.

Sin correr nada: hacé lo mismo en papel.

**Para retomar:** guardá `prediccion.txt` y los motivos.

## 3. Comprobar un hecho (35 min)

Abrí `verificador.py` con un editor de texto. Vas a completar cuatro lugares: dos en esta parte y dos en la siguiente. Los textos entre comillas que empiezan con «falta» marcan dónde.

**`revisar_hecho(evidencia, datos)`** recibe la evidencia de un hecho como un diccionario. La de A-01 es:

```python
{"cita": "E-102", "campo": "resultado", "valor": "fallido"}
```

Devuelve dos cosas separadas por una coma, el estado y el motivo: `return RECHAZADA, "no existe"`. Si está comprobada, el motivo puede ir vacío: `return COMPROBADA, ""`.

1. Escribí en papel, en orden, las tres preguntas que tiene que hacer. ¿Qué pasa si hacés la tercera cuando la primera dio que no?
2. Pasalas a código. Te sirven:

   | Python | Qué da |
   | --- | --- |
   | `datos["registros"].get("E-102")` | El registro con ese id, como diccionario, o `None` si no existe |
   | `"origen" in registro` | `True` si el registro tiene ese campo |
   | `registro["origen"]` | El valor de ese campo. Si no está, el programa se corta |
   | `f"{campo} = {valor}"` | Un texto con los valores de esas dos variables, sean textos o números. Guardá antes cada dato en una variable |

   Mirá aparte que el campo exista: `registro.get("origen")` da `None` cuando falta, y un agente también puede citar `None` como valor.
3. Al final del archivo, en **`redactar`**, armá el texto de un hecho. Tiene que llevar la cita, el campo y el valor **que está en el registro**, y nada de lo que escribió el agente. `contexto(registro)` te da la hora, la fuente, el equipo y la cuenta.
4. Antes de correr, decí cuántos renglones que empiezan con «hecho» van a decir `bien`. Después:

   ```sh
   python3 revisar.py
   ```

   Usa afirmaciones de otro lugar inventado, no las catorce. Cada renglón dice `bien` o `FALLA`. Las ausencias y las deducciones que hay que aceptar fallan todavía: son de la parte 4. Seguí hasta que los ocho de «hecho» y el de «texto de un hecho» digan `bien`.

Un verificador que rechaza todo ya pasa muchos renglones. ¿Cuáles lo descubren?

Sin correr nada: escribí las tres preguntas y aplicalas a los ocho hechos de la tabla.

**Para retomar:** guardá `verificador.py`. Este es el mejor lugar para cortar.

## 4. Ausencias y deducciones (35 min)

**`revisar_ausencia(evidencia, datos)`** recibe la fuente, lo que se buscó, los equipos y las horas. Dos funciones ya vienen hechas, y el último renglón muestra cómo recorrer los tramos:

| Función | Qué da |
| --- | --- |
| `buscar(evidencia, datos)` | La lista de eventos que encuentra la consulta. Vacía si no hay ninguno |
| `tramos_completos(evidencia["fuente"], equipo, datos)` | Los tramos completos de un equipo, como pares `[desde, hasta]`. Vacía si no manda nada |
| `for desde, hasta in tramos_completos(…):` | Recorre los tramos de a uno, con sus dos horas |

Las horas son textos como `2026-12-15T02:20:00Z`. Como tienen siempre la misma forma, `<=` las compara bien.

1. Escribí en papel cuándo un tramo cubre el período entero. Probalo con A-08: ¿alguno de los dos tramos de `bar-1` alcanza?
2. Con dos equipos, ¿tienen que estar completos los dos o alcanza con uno? Escribí qué diría de más tu programa si eligieras mal.
3. Pasalo a código. Primero, si `buscar` encuentra algo, se rechaza. Después, para cada equipo de `evidencia["equipos"]`, tiene que haber **un** tramo que cubra todo el período. En la tabla, dos tramos pegados ya vienen unidos: no hace falta sumarlos.
4. En **`revisar`**, cambiá el último `return` para las deducciones. ¿Por qué no depende de si sus apoyos están comprobados?
5. Leé `forma` en `comun.py`: rechaza, antes de llegar a tus funciones, lo que no se puede revisar. ¿Por qué rechaza una búsqueda por un campo que la fuente no anota?
6. Decí cuántos `FALLA` esperás y corré `python3 revisar.py` hasta que diga «Todo bien».

Sin correr nada: aplicá las mismas preguntas a las cuatro ausencias de la tabla.

**Para retomar:** guardá `verificador.py`.

## 5. Las catorce, y las tuyas (30 min)

1. Corré las catorce:

   ```sh
   python3 correr.py
   ```

   El renglón «programa» es el texto armado con los datos; «agente», lo que escribió el fake model, sin comprobar. Donde salió distinto de lo previsto, escribí por qué.
2. Compará los dos renglones en las comprobadas. Anotá en cuáles el agente **agregó** algo o **dijo otra cosa**, y qué tendría que mirar una persona. Hay una que no podés dejar pasar.
3. Para las rechazadas, separá lo que los datos contradicen de lo que no se sabe. Una tiene una parte de cada lado: decí cuál es y qué va en cada uno.
4. Escribí por qué el verificador no puede frenar A-14, aunque sus dos apoyos estén comprobados. Buscá en la tabla un evento que la ponga en duda.
5. Abrí `mias.json`: trae un hecho y una ausencia válidos. Agregá cuatro, con ids `B-03` a `B-06`, y predecí cada una:
   - el hecho con **un** dato de la evidencia cambiado que lo vuelva falso;
   - la ausencia con **un** dato de la evidencia cambiado que la vuelva falsa;
   - la ausencia con un dato cambiado que **siga siendo cierta**;
   - el hecho con la misma evidencia y un **texto** falso.

   ```sh
   python3 correr.py mias.json
   ```

   Copiá una afirmación entera, con sus llaves, y poné una coma entre una y otra.
6. ¿Qué te dice la última sobre la palabra «comprobada»?

Sin correr nada: usá la salida guardada para los puntos 1 a 4 y resolvé el 5 a mano.

**Para retomar:** guardá las dos salidas, `mias.json` y tus notas.

## 6. La sala de escape (25 min)

En papel y **sin ayuda**. Caso ficticio. Una sala de escape guarda en la fuente `puertas` cada vez que alguien apoya una tarjeta. Todo es del mismo sábado:

| id | hora | puerta | tarjeta | resultado |
| --- | --- | --- | --- | --- |
| P-1 | 19:05 | cabina | T-4 | abrió |
| P-2 | 20:40 | taller | T-9 | rechazada |
| P-3 | 21:15 | cabina | T-4 | abrió |

Tramos completos: `cabina`, de 18:00 a 24:00; `taller`, de 18:00 a 20:00 y de 20:30 a 24:00. La herramienta `tarjetas` contestó C-1, sobre T-9: `estado` = vencida; y C-2, sobre T-4: `persona` = sin dato.

Un agente entregó:

| | Tipo | Texto | Evidencia |
| --- | --- | --- | --- |
| 1 | hecho | T-9 abrió el taller a las 20:40 | P-2, resultado = rechazada |
| 2 | hecho | T-4 es de Bruno | C-2, persona = Bruno |
| 3 | ausencia | T-9 no pasó por la cabina | puertas, tarjeta = T-9, en cabina, de 18:00 a 24:00 |
| 4 | ausencia | T-4 no pasó por el taller antes de las nueve | puertas, tarjeta = T-4, en taller, de 19:30 a 21:00 |
| 5 | hecho | T-9 está vencida | C-1, estado = vencida |
| 6 | deduccion | Quien usó T-9 no sabía que estaba vencida | 1 y 5 |

Y alguien escribió este verificador de ausencias:

```python
def revisar_ausencia(evidencia, datos):
    if buscar(evidencia, datos):
        return RECHAZADA, "la consulta encuentra eventos"
    for equipo in evidencia["equipos"]:
        for desde, hasta in tramos_completos(evidencia["fuente"], equipo, datos):
            if desde <= evidencia["desde"] and evidencia["hasta"] <= hasta:
                return COMPROBADA, ""
    return RECHAZADA, "faltan datos"
```

Entregá:

- el estado de las seis, con el motivo de los rechazos;
- de las comprobadas, cuál tiene un texto que no se puede usar y qué escribiría el programa en su lugar;
- para la 6, otra explicación posible y un dato que ayudaría a separarlas;
- **una ausencia nueva**, sobre estas dos puertas, que ese verificador da por comprobada y no debería. Escribí la fuente, la tarjeta, las puertas y las horas;
- cómo lo corregís sin que rechace la 3.

**Para retomar:** guardá tu respuesta antes de abrir la solución.

## Salida guardada para la vía sin correr nada

De una corrida real de `python3 correr.py`, hecha el 27 de diciembre de 2026 en Linux con Python 3.14.4, con el verificador de la solución. Mirala recién en la parte 5. El motivo de tus rechazos puede tener otras palabras.

```text
Pregunta: ¿Qué pasó con la cuenta lavadero en la madrugada del martes 15?

A-01  comprobada
  programa: E-102 (2026-12-15T02:11:04Z, ingresos, reservas, lavadero): resultado = fallido
  agente:   La cuenta lavadero falló un ingreso a reservas a las 02:11:04.

A-02  comprobada
  programa: E-105 (2026-12-15T02:14:20Z, ingresos, reservas, lavadero): origen = 203.0.113.24
  agente:   A las 02:14 la cuenta entró a reservas desde la dirección 203.0.113.24.

A-03  rechazada
  motivo:   R-1 dice resultado = sin dato
  agente:   La dirección 203.0.113.24 es peligrosa, según la herramienta de reputación.

A-04  comprobada
  programa: ingresos, hotel-1, de 2026-12-15T01:00:00Z a 2026-12-15T04:00:00Z: ningún evento registrado con cuenta = lavadero
  agente:   Nadie usó la cuenta lavadero en hotel-1 entre la 01:00 y las 04:00.

A-05  rechazada
  motivo:   E-117 no existe
  agente:   A las 02:17 cambiaron la clave de la cuenta.

A-06  comprobada
  programa: E-106 (2026-12-15T02:19:45Z, archivos, reservas, lavadero): objeto = turnos-lavadero.csv
  agente:   A las 02:19 la cuenta descargó turnos-lavadero.csv.

A-07  para revisar
  motivo:   si los hechos la sostienen lo decide una persona
  se apoya: A-01 (comprobada), A-02 (comprobada), A-03 (rechazada)
  agente:   Alguien de afuera probó claves hasta acertar.

A-08  rechazada
  motivo:   no se sabe: faltan datos de bar-1 en ese período
  agente:   La cuenta no se usó en bar-1 entre las 02:00 y las 03:00.

A-09  comprobada
  programa: E-108 (2026-12-15T02:31:40Z, ingresos, carpetas, lavadero): resultado = fallido
  agente:   A las 02:31 la cuenta también entró en carpetas.

A-10  rechazada
  motivo:   R-2 dice responsable = Damián Ojeda
  agente:   Quien responde por el equipo reservas es Elsa Barrios.

A-11  comprobada
  programa: archivos, reservas, carpetas, de 2026-12-15T02:20:00Z a 2026-12-15T04:00:00Z: ningún evento registrado con cuenta = lavadero y accion = descarga
  agente:   Después de las 02:20 la cuenta no descargó nada más.

A-12  rechazada
  motivo:   la consulta encuentra E-101
  agente:   La cuenta recepcion no entró a hotel-1 esa madrugada.

A-13  comprobada
  programa: R-3 (2026-12-15T08:10:15Z, cuentas, lavadero): tipo = compartida
  agente:   La cuenta lavadero la usan varias personas.

A-14  para revisar
  motivo:   si los hechos la sostienen lo decide una persona
  se apoya: A-02 (comprobada), A-06 (comprobada)
  agente:   El acceso terminó con esa descarga, así que no hace falta cambiar la clave.

comprobada: 7, rechazada: 5, para revisar: 2
Distintas de lo previsto: 0
Los renglones «agente» no los comprobó nadie: compará cada uno con el del programa.
```

> **Fuente:** las lecturas de la parte 1 son del Australian Signals Directorate y otros organismos, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es), y de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). El caso, los datos y el laboratorio son propios.
