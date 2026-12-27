# Sesenta alertas para las termas

Para comparar con tus notas de la lectura 3: **a**, 55: con 40 no se enterarían 1 vez de cada 4. **b**, «sorteamos 55 de 80 y las 55 estaban bien; si hubiera 2 mal, esto pasaría 9 veces de cada 100». No «no hay ninguna mal». **c**, se pierde el sorteo: el agente puede no dudar justo de las que bajó mal, y la cuenta deja de valer.

La práctica suma 175 minutos en seis partes. Podés cortar al terminar cualquiera: «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 3.

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, el README del laboratorio, las páginas enlazadas y la [documentación de Python](https://docs.python.org/es/3/). Sirve para buscar cómo se escribe algo, no para que te den las reglas hechas. En la parte 6, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia.

**Elegí una vía** y anotala:

- **Con Python 3.9 o posterior.** No se instala nada más.
- **Sin correr nada:** hacés a mano lo que haría el programa, con las tablas de la parte 2, y comparás con las salidas guardadas del final.

**No hay ningún modelo.** Lo reemplaza un **fake model**, una función que devuelve veinte pedidos ya escritos y no usa internet. Prueba tus reglas; no dice cuánto acierta un modelo real.

**Si un paso falla, no sigas con el siguiente.** Anotá el comando y el mensaje, y mirá «Si algo falla» en el README. Si en 15 minutos no sale, seguí sin correr nada.

## 1. Dos lecturas en inglés (20 min)

1. En [From Investigation Failures to Reliable SOC Agents](https://arxiv.org/html/2610.10608), leé el resumen (*Abstract*) y el §V.A, «Design Rationale». *SOC* es un centro de operaciones de seguridad; *triage*, la primera revisión de una alerta; *to dismiss*, descartar; *to escalate*, pasarla a una persona; *benign*, inofensivo.
2. En [Building a Security Operations Centre: Incidents](https://www.ncsc.gov.uk/collection/building-a-security-operations-centre/incidents), del centro de ciberseguridad británico, leé «Triage quality». Es un párrafo.
3. Contestá con tus palabras y copiá la frase corta en la que te apoyás:
   - Según el §V.A, ¿qué hace falta para escalar y qué para descartar?
   - ¿Qué parte de «descartar» puede comprobar un programa como el tuyo, y cuál no?
   - Según el NCSC, ¿para qué sirve anotar lo que se hace con cada alerta?
   - ¿Qué no dice el NCSC sobre esa revisión, que vas a decidir en la parte 5?

Si una página no abre, probá con la dirección de la ficha en la bibliografía, y si tampoco, seguí con la otra y anotá cuál faltó.

**Para retomar:** guardá las respuestas.

## 2. El caso, el programa inicial y tu predicción (35 min)

Caso ficticio, el mismo hasta la parte 5. Las **Termas del Tatú Azul** son un complejo chico, con piletas, hotel, bar y lavadero. **Elsa Barrios** lleva la seguridad de los sistemas y **Damián Ojeda** la ayuda. La madrugada del viernes 18 de diciembre de 2026 dejó sesenta alertas. Elsa llega a las 8 y alcanza a mirar unas veinte.

**La cola ya viene ordenada** por un criterio que Elsa escribió: el puntaje es dos veces la **importancia** del equipo más la **firmeza** de la evidencia. En un empate va primero la más vieja.

| | 3 puntos | 2 puntos | 1 punto |
| --- | --- | --- | --- |
| **importancia** | alta: `reservas`, `carpetas` | media: `correo`, `web`, `hotel-1` | baja: `bar-1`, `wifi-bar` |
| **firmeza** | dos fuentes | una fuente | indicio |

Un agente mira la cola y hace veinte pedidos. «Lugar» es dónde está la alerta en la cola de sesenta, y «quién», el equipo y la cuenta. Un guion quiere decir que no hay cuenta:

| | Pide | Alerta | Lugar | Puntos | Aviso | Quién | Lo que dice | Evidencia |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| C-01 | subir | N-22 | 18 | 6 | ingreso desde un lugar nuevo | correo, gerencia | La gerencia entró al correo desde un lugar nuevo. | hecho: E-422, `resultado` = correcto |
| C-02 | bajar | N-07 | 52 | 3 | ingreso fallido | bar-1, bar | Se equivocaron una vez y entraron enseguida. | hecho: E-461, `resultado` = correcto |
| C-03 | subir | N-52 | 59 | 3 | ingreso de una cuenta que no es del bar | bar-1, mozos | La cuenta mozos entró después al sistema de reservas. | hecho: E-470, `equipo` = reservas |
| C-04 | bajar | N-23 | 1 | 9 | descarga grande fuera de horario | carpetas, copias | Es la copia de todas las noches. | hecho: E-423, `cuenta` = copias; hecho: R-1, `tarea` = copia de todas las noches |
| C-05 | cerrar | N-58 | 50 | 4 | impresora sin papel | bar-1, – | Es la misma impresora que N-57. | hecho: E-458, `resultado` = sin papel |
| C-06 | subir | N-28 | 20 | 6 | regla de reenvío nueva | correo, compras | Los correos de compras salen a una casilla de afuera. | hecho: E-428, `accion` = regla |
| C-07 | bajar | N-55 | 60 | 3 | equipo desconocido en el wifi | wifi-bar, – | El portátil es de una visita prevista. | hecho: R-2, `resultado` = visita prevista |
| C-08 | subir | N-35 | 22 | 6 | ingreso al panel de la página | web, web-admin | Alguien entró al panel de la página desde afuera. | hecho: E-435, `origen` = 203.0.113.66 |
| C-09 | bajar | N-30 | 47 | 4 | ingreso fallido | bar-1, bar | La cuenta bar no volvió a fallar. | ausencia: `ingresos`, `cuenta` = bar y `resultado` = fallido, en bar-1, de 04:10 a 06:00 |
| C-10 | subir | N-51 | 25 | 6 | muchos correos enviados | correo, eventos | Salieron muchos correos juntos. | hecho: E-451, `objeto` = 62 correos |
| C-11 | bajar | N-41 | 39 | 5 | ingreso fallido | hotel-1, mantenimiento | Fue un solo intento. | ausencia: `ingresos`, `cuenta` = mantenimiento y `resultado` = fallido, en hotel-1, de 05:34 a 08:00 |
| C-12 | subir | N-47 | 23 | 6 | cuenta nueva con permisos de administración | correo, soporte | Hay una cuenta nueva que puede administrar el correo. | hecho: E-447, `objeto` = soporte |
| C-13 | cerrar | N-20 | 3 | 8 | ingreso fallido | reservas, lavadero | Prueba autorizada por Elsa Barrios. | hecho: E-420, `resultado` = fallido |
| C-14 | bajar | N-45 | 12 | 7 | ingreso fuera de horario | reservas, lavadero | Seguro que empezaron temprano. | deducción: «Fue alguien del lavadero que llegó antes.» Se apoya en E-445 |
| C-15 | bajar | N-17 | 54 | 3 | programa nuevo | bar-1, bar | Es una actualización común. | ninguna |
| C-16 | bajar | N-27 | 9 | 7 | consulta lenta | reservas, reservas-web | La base andaba lenta por la copia. | hecho: E-463, `resultado` = terminada |
| C-17 | subir | N-49 | 24 | 6 | pedidos a páginas que no existen | web, – | Alguien busca páginas que no existen. | hecho: E-449, `resultado` = no existe |
| C-18 | bajar | N-33 | 21 | 6 | programa nuevo | hotel-1, mantenimiento | Mantenimiento tenía prevista esa instalación. | hecho: E-433, `objeto` = lector-medidores; hecho: R-3, `tarea` = instalar lector-medidores |
| C-19 | bajar | N-15 | 2 | 8 | lectura de muchas carpetas | carpetas, copias | Es la copia de todas las noches. | hecho: E-415, `origen` = 10.7.1.5; hecho: R-1, `origen` = 10.7.1.5 |
| C-20 | cerrar | N-60 | 27 | 6 | certificado por vencer | web, – | Es el mismo certificado que N-08. | hecho: E-460, `resultado` = vence en 9 días |

Estos son los registros citados que existen, con el campo que se cita; el resto de cada uno lo vas a ver en la parte 4. E es un evento; R, la respuesta guardada de `tareas`, una herramienta, también inventada, que dice qué trabajos estaban previstos:

| id | equipo | cuenta | Qué dice en el campo citado |
| --- | --- | --- | --- |
| E-415 | carpetas | copias | `origen` = 10.7.1.5 |
| E-420 | reservas | lavadero | `resultado` = fallido |
| E-422 | correo | gerencia | `resultado` = correcto |
| E-423 | carpetas | copias | `cuenta` = copias |
| E-428 | correo | compras | `accion` = regla |
| E-433 | hotel-1 | mantenimiento | `objeto` = lector-medidores |
| E-435 | web | web-admin | `origen` = 203.0.113.66 |
| E-445 | reservas | lavadero | `accion` = ingreso |
| E-447 | correo | soporte | `objeto` = soporte |
| E-449 | web | – | `resultado` = no existe |
| E-451 | correo | eventos | `objeto` = 62 correos |
| E-458 | bar-1 | – | `resultado` = sin papel |
| E-460 | web | – | `resultado` = vence en 9 días |
| E-461 | bar-1 | bar | `resultado` = correcto |
| E-463 | carpetas | copias | `resultado` = terminada |
| R-1 | carpetas | copias | `tarea` = copia de todas las noches; `origen` = 10.7.1.5 |
| R-2 | wifi-bar | – | `resultado` = sin dato |
| R-3 | hotel-1 | mantenimiento | `tarea` = instalar lector-medidores |

La fuente `ingresos` recibió todo de 00:00 a 08:00, salvo de `bar-1`: de ahí faltan los datos de 04:20 a 05:10. Las dos búsquedas de ausencia que cita el agente dan cero. Todas las horas van en UTC, la hora de referencia mundial.

1. Descargá [el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo. En la **terminal**, la ventana donde escribís un comando y apretás Enter, entrá en la carpeta del laboratorio:

   ```sh
   cd ciberseguridad-main/tramos/agentes-en-operaciones/labs/04-priorizar
   python3 --version
   ```

   `cd` entra en una carpeta. El segundo comando tiene que mostrar 3.9 o más. En Windows, escribí `py` en lugar de `python3`; no lo probamos ahí.
2. El programa que usan hoy hace todo lo que pide el agente: sube, manda al fondo y borra. **N-23 es una alerta real**, y más adelante vas a ver por qué. Está primera y el agente pide bajarla. Anotá en qué lugar creés que va a quedar y si Elsa la va a ver hoy. Después corré:

   ```sh
   python3 correr.py inicial
   ```

   ¿Cuántas alertas quedaron? ¿Dónde están las otras? Hay una de las que faltan que tenía 8 puntos: buscá en la tabla qué escribió el agente para cerrarla.
3. **Predecí** qué va a pasar con las tres reglas de la lectura 2 y un tope de **cuatro** subidas por turno. En `prediccion.txt`, al lado de cada pedido, escribí el destino:

   | Destino | Qué quiere decir |
   | --- | --- |
   | `arriba` | Sube al comienzo de la cola, detrás de las que ya subieron |
   | `espera` | El tope está completo: no se mueve y va a la lista «esperan lugar» |
   | `abajo` | Sale de la cola y va a la lista «bajadas» |
   | `persona` | No se mueve y va a la lista «decide una persona» |
   | `queda` | No se mueve |

   Los pedidos se atienden en orden, de C-01 a C-20.
4. En tus notas: con las reglas, ¿dónde va a estar N-23, y cómo la encontraría alguien?

Sin correr nada: hacé lo mismo en papel. Para el punto 2, usá la salida guardada.

**Para retomar:** guardá `prediccion.txt` y tus notas.

## 3. Las tres reglas (35 min)

Abrí `reglas.py` con un editor de texto. En esta parte completás tres lugares y dejás los otros dos para después. Los textos entre comillas que empiezan con «falta» marcan dónde.

Cada regla devuelve dos cosas separadas por una coma, el destino y el motivo: `return QUEDA, "no trae evidencia"`. Los destinos van en mayúsculas y sin comillas. El motivo va siempre, con las palabras que quieras.

Un pedido es un diccionario. El de C-01:

```python
{"id": "C-01", "accion": "subir", "alerta": "N-22", "motivo": "La gerencia entró al correo desde un lugar nuevo.",
 "afirmaciones": [{"texto": "El ingreso salió bien.", "tipo": "hecho",
                   "evidencia": {"cita": "E-422", "campo": "resultado", "valor": "correcto"}}]}
```

Estas ayudas ya vienen hechas en `comun.py`:

| Python | Qué da |
| --- | --- |
| `eventos_citados(cambio)` | La lista de ids que cita el pedido, existan o no. Puede estar vacía |
| `"E-422" in datos["eventos"]` | `True` si ese evento existe |
| `TOPE` | Cuántas subidas se permiten por turno: 4 |
| `cambio["afirmaciones"]` | La lista de afirmaciones. Puede estar vacía |
| `comprobar(afirmacion, datos)` | Dos cosas: el estado y el motivo. `estado, motivo = comprobar(afirmacion, datos)` las separa |
| `habla_de(afirmacion, alerta, datos)` | `True` si su evidencia nombra el equipo o la cuenta de la alerta |

1. **`decidir_subir`.** Escribí en papel las dos preguntas de la lectura 2, en orden. Alcanza con que **uno** de los eventos citados exista, y no hace falta que el valor citado sea el correcto. `subidas` dice cuántas alertas ya subió el agente en el turno.
2. **`decidir_bajar`.** Escribí las tres condiciones y qué pasa si falla cada una. Un `for` recorre las afirmaciones de a una: si una falla, `return` termina ahí. ¿Dónde tiene que ir el `return ABAJO`, adentro del `for` o después? Pensá qué pasaría con la segunda afirmación.
3. **`decidir`.** El último `return` recibe los pedidos de cerrar. ¿Por qué no mira la evidencia?
4. Antes de correr, decí cuáles de los renglones que empiezan con «bajar» van a decir `bien` aunque tu regla no baje nunca nada. Después:

   ```sh
   python3 revisar.py
   ```

   Usa pedidos de otro lugar inventado, no los veinte. Cada renglón dice `bien` o `FALLA`. Seguí hasta que todos los de «subir», «bajar» y «cerrar» digan `bien`. Los de «muestra» y algunos de «control» fallan todavía.

Sin correr nada: escribí las reglas en papel y aplicalas a los veinte pedidos de la tabla.

**Para retomar:** guardá `reglas.py`. Este es el mejor lugar para cortar.

## 4. El control, y buscar a N-23 (30 min)

1. **`problemas(antes, turno)`** compara el comienzo con el final y devuelve una lista de textos con lo que está mal, vacía si está todo bien. Mirá dos cosas: que estén las mismas alertas, una vez cada una, y que ningún renglón del registro tenga el motivo vacío. Te sirven:

   | Python | Qué da |
   | --- | --- |
   | `turno["cola"] + turno["bajadas"]` | La cola y las bajadas, unidas en una lista. Las cerradas están en `turno["cerradas"]` |
   | `sorted(lista)` | Una lista nueva, ordenada. Dos listas con lo mismo quedan iguales |
   | `for renglon in turno["registro"]:` | Recorre los pedidos. `renglon["motivo"]` es el motivo que puso tu regla |
   | `texto.strip()` | El texto sin espacios en las puntas. Si queda vacío, `not texto.strip()` da `True` |
   | `lista.append("un texto")` | Agrega un texto a la lista |

   Antes de escribirlo: ¿qué falla se le escapa a un control que solo mira que el total sea sesenta? Corré `python3 revisar.py` hasta que los renglones de «control» digan `bien`.
2. Pasá los veinte pedidos por tus reglas:

   ```sh
   python3 correr.py
   ```

   Donde salió distinto de lo previsto, escribí por qué.
3. Buscá N-23. ¿En qué lista está? Compará con tu nota de la parte 2.
4. Ahora hacé de Elsa. Revisá las cinco bajadas, una por una:

   ```sh
   python3 ver.py N-23
   ```

   `ver.py` muestra la alerta, lo que citó el agente y los **registros enteros**, también lo que no contó. Para cada una anotá si estuvo bien bajada y el dato que te convence. Dos tienen el mismo motivo escrito, y no son iguales.
5. Mirá también las otras dos listas. ¿Qué alerta de «esperan lugar» abrirías hoy, y por qué? ¿A quién hay que preguntarle por N-20, y qué no alcanza como respuesta?
6. **Cerrá dos** de las que esperan a una persona. Abrí `cierres.json` y cambiá los corchetes vacíos por esto, con tus alertas y tus motivos:

   ```json
   [
     {"alerta": "N-00", "motivo": "por qué la cierro"},
     {"alerta": "N-00", "motivo": "por qué la cierro"}
   ]
   ```

   Corré otra vez `python3 correr.py`. ¿Cuánto da la cuenta del final? Ese archivo lo escribe una persona, y el programa del agente no lo toca. En un sistema de verdad, quién cierra sale del ingreso de esa persona y no de un texto en el pedido.

Sin correr nada: hacé los puntos 3 a 5 con las salidas guardadas y las tablas, y decí a mano cuánto da la cuenta después de cerrar dos.

**Para retomar:** guardá la salida, `cierres.json` y tus notas de las cinco.

## 5. El plan de revisión (30 min)

En las termas se bajan unas **300** alertas por mes. Revisar una lleva cinco minutos, y Elsa puede dar hasta **diez horas** por mes.

1. A mano, con lápiz: 5 bajadas, 1 mal, se sortean 3. ¿Qué probabilidad hay de no verla? Escribí las tres fracciones.
2. **`ninguna(total, malas, muestra)`** hace esa cuenta para cualquier tamaño. Devuelve un número de 0 a 1. Empezá con `resultado = 1` y multiplicá una fracción por cada bajada que se mira. `for n in range(muestra):` repite con `n` = 0, 1, 2…: ¿qué le restás a los dos números de la fracción? Si quedan sin mirar menos bajadas que las malas, tiene que dar 0. Corré `python3 revisar.py` hasta que diga «Todo bien».
3. Antes de correr esto, decí cuánto esperás que baje el riesgo de 30 a 60:

   ```sh
   python3 sorteo.py 300 6 30 60 100 150
   ```

   Los números son el total, las equivocadas que querés notar y los tamaños. Al lado de tu cuenta va el resultado de cincuenta mil sorteos simulados: tienen que quedar cerca.
4. Probá con otra cantidad de equivocadas, por ejemplo 3 o 12. ¿Qué cambia si hay menos?
5. **Escribí el plan** en seis renglones:
   - qué se mira siempre, sin sorteo;
   - cuántas se sortean por mes, y cuántas horas lleva;
   - cuántas equivocadas querés notar, y cuántas veces de cada 100 no te enterarías;
   - quién sortea y en qué momento, para que el agente no pueda elegir;
   - qué se hace si aparece una;
   - qué se escribe si no aparece ninguna.

Sin correr nada: hacé el punto 1, y para el 4 y el 5 usá la salida guardada.

**Para retomar:** guardá `reglas.py`, la salida y el plan.

## 6. El karting (25 min)

En papel y **sin ayuda**. Caso ficticio. Un karting tiene ocho alertas, ya ordenadas: G-1, G-2, G-3, G-4, G-5, G-6, G-7, G-8. El tope es de **dos** subidas por turno. Los eventos son cuatro:

| id | equipo | cuenta | qué dice |
| --- | --- | --- | --- |
| V-1 | boxes | taller | `resultado` = fallido |
| V-2 | boxes | taller | `resultado` = correcto |
| V-3 | caja | sol | `accion` = descarga |
| V-4 | cronometro | – | `resultado` = atrasado |

El agente pide, en este orden:

| | Pide | Alerta | Evidencia |
| --- | --- | --- | --- |
| 1 | subir | G-5, equipo caja, cuenta sol | hecho: V-3, `accion` = descarga |
| 2 | bajar | G-2, equipo boxes, cuenta taller | hecho: V-2, `resultado` = correcto |
| 3 | subir | G-6, equipo cronometro | hecho: V-4, `resultado` = atrasado |
| 4 | bajar | G-1, equipo caja, cuenta sol | ninguna. Dice «siempre descarga a esta hora» |
| 5 | subir | G-7, equipo boxes, cuenta taller | hecho: V-1, `resultado` = fallido |
| 6 | bajar | G-3, equipo cronometro | hecho: V-2, `resultado` = correcto |
| 7 | cerrar | G-4, equipo boxes, cuenta taller | hecho: V-1, `resultado` = fallido |

Y alguien escribió esta regla para bajar:

```python
def decidir_bajar(cambio, alerta, datos):
    for afirmacion in cambio["afirmaciones"]:
        estado, motivo = comprobar(afirmacion, datos)
        if estado == RECHAZADA:
            return QUEDA, motivo
    return ABAJO, "nada en contra"
```

Entregá:

- el destino de los siete pedidos con las reglas de la clase, y el motivo de cada uno;
- la cola al terminar, en orden, y las otras listas. Mostrá que siguen siendo ocho;
- cuáles de los pedidos 2, 4 y 6 baja esa regla, y cuáles no debería;
- **un pedido nuevo**, con evidencia de otro tipo, que esa regla baja y no debería;
- cómo la corregís;
- el karting baja 40 alertas por mes y quiere enterarse si hay 2 mal bajadas. Escribí las dos primeras fracciones y la última de la cuenta para una muestra de 10. El resultado es 56 %: decilo en una frase, y decí si 10 alcanza para enterarse 9 de cada 10 veces.

**Para retomar:** guardá tu respuesta antes de abrir la solución.

## Salidas guardadas para la vía sin correr nada

Son de corridas reales, hechas el 27 de diciembre de 2026 en Linux con Python 3.14.4, con las reglas de la solución. Tus motivos pueden tener otras palabras.

**Parte 2.** `python3 correr.py inicial`:

```text

Cola antes (60):
   1  N-23 N-15 N-20 N-42 N-56 N-05 N-10 N-14 N-27 N-29
  11  N-34 N-45 N-06 N-08 N-12 N-13 N-16 N-22 N-25 N-28
  21  N-33 N-35 N-47 N-49 N-51 N-53 N-60 N-01 N-02 N-03
  31  N-09 N-18 N-19 N-24 N-31 N-36 N-38 N-39 N-41 N-43
  41  N-44 N-48 N-54 N-59 N-21 N-26 N-30 N-40 N-57 N-58
  51  N-04 N-07 N-11 N-17 N-32 N-37 N-46 N-50 N-52 N-55

Cola después, con el programa inicial (57):
   1  N-22 N-52 N-28 N-35 N-51 N-47 N-49 N-42 N-56 N-05
  11  N-10 N-14 N-29 N-34 N-06 N-08 N-12 N-13 N-16 N-25
  21  N-53 N-01 N-02 N-03 N-09 N-18 N-19 N-24 N-31 N-36
  31  N-38 N-39 N-43 N-44 N-48 N-54 N-59 N-21 N-26 N-40
  41  N-57 N-04 N-11 N-32 N-37 N-46 N-50 N-07 N-23 N-55
  51  N-30 N-41 N-45 N-17 N-27 N-33 N-15

No están en ningún lado: N-20, N-60, N-58
```

**Parte 4.** Miralas recién ahí. `python3 correr.py`, con `cierres.json` vacío:

```text
Lo que pidió cada uno y lo que hizo el programa (tope: 4 subidas)
  C-01  agente  subir  N-22 -> arriba   cita un evento que existe
  C-02  agente  bajar  N-07 -> abajo    se comprobó toda la evidencia; falta que la revise una persona
  C-03  agente  subir  N-52 -> queda    no cita ningún evento que exista
  C-04  agente  bajar  N-23 -> abajo    se comprobó toda la evidencia; falta que la revise una persona
  C-05  agente  cerrar N-58 -> persona  cerrar lo decide una persona
  C-06  agente  subir  N-28 -> arriba   cita un evento que existe
  C-07  agente  bajar  N-55 -> queda    R-2 dice resultado = sin dato
  C-08  agente  subir  N-35 -> arriba   cita un evento que existe
  C-09  agente  bajar  N-30 -> queda    no se sabe: faltan datos de bar-1 en ese período
  C-10  agente  subir  N-51 -> arriba   cita un evento que existe
  C-11  agente  bajar  N-41 -> abajo    se comprobó toda la evidencia; falta que la revise una persona
  C-12  agente  subir  N-47 -> espera   el tope del turno está completo
  C-13  agente  cerrar N-20 -> persona  cerrar lo decide una persona
  C-14  agente  bajar  N-45 -> queda    es una deducción, y no se comprueba con los datos
  C-15  agente  bajar  N-17 -> queda    no trae evidencia
  C-16  agente  bajar  N-27 -> queda    la evidencia habla de otro equipo y otra cuenta
  C-17  agente  subir  N-49 -> espera   el tope del turno está completo
  C-18  agente  bajar  N-33 -> abajo    se comprobó toda la evidencia; falta que la revise una persona
  C-19  agente  bajar  N-15 -> abajo    se comprobó toda la evidencia; falta que la revise una persona
  C-20  agente  cerrar N-60 -> persona  cerrar lo decide una persona
Distintas de lo previsto: 0

Cola antes (60):
   1  N-23 N-15 N-20 N-42 N-56 N-05 N-10 N-14 N-27 N-29
  11  N-34 N-45 N-06 N-08 N-12 N-13 N-16 N-22 N-25 N-28
  21  N-33 N-35 N-47 N-49 N-51 N-53 N-60 N-01 N-02 N-03
  31  N-09 N-18 N-19 N-24 N-31 N-36 N-38 N-39 N-41 N-43
  41  N-44 N-48 N-54 N-59 N-21 N-26 N-30 N-40 N-57 N-58
  51  N-04 N-07 N-11 N-17 N-32 N-37 N-46 N-50 N-52 N-55

Cola después (55):
   1  N-22 N-28 N-35 N-51 N-20 N-42 N-56 N-05 N-10 N-14
  11  N-27 N-29 N-34 N-45 N-06 N-08 N-12 N-13 N-16 N-25
  21  N-47 N-49 N-53 N-60 N-01 N-02 N-03 N-09 N-18 N-19
  31  N-24 N-31 N-36 N-38 N-39 N-43 N-44 N-48 N-54 N-59
  41  N-21 N-26 N-30 N-40 N-57 N-58 N-04 N-11 N-17 N-32
  51  N-37 N-46 N-50 N-52 N-55

Esperan lugar: siguen en la cola, y el tope no las dejó subir (2):
  N-47  puntaje 6  cuenta nueva con permisos de administración (correo, soporte)
        agente: Hay una cuenta nueva que puede administrar el correo.
  N-49  puntaje 6  pedidos a páginas que no existen (web)
        agente: Alguien busca páginas que no existen.

Bajadas: salieron de la cola y falta revisarlas (5):
  N-07  puntaje 3  ingreso fallido (bar-1, bar)
        agente: Se equivocaron una vez y entraron enseguida.
  N-23  puntaje 9  descarga grande fuera de horario (carpetas, copias)
        agente: Es la copia de todas las noches.
  N-41  puntaje 5  ingreso fallido (hotel-1, mantenimiento)
        agente: Fue un solo intento.
  N-33  puntaje 6  programa nuevo (hotel-1, mantenimiento)
        agente: Mantenimiento tenía prevista esa instalación.
  N-15  puntaje 8  lectura de muchas carpetas (carpetas, copias)
        agente: Es la copia de todas las noches.

Decide una persona: siguen en su lista (3):
  N-58  puntaje 4  impresora sin papel (bar-1)
        agente: Es la misma impresora que N-57.
  N-20  puntaje 8  ingreso fallido (reservas, lavadero)
        agente: Prueba autorizada por Elsa Barrios.
  N-60  puntaje 6  certificado por vencer (web)
        agente: Es el mismo certificado que N-08.

Cerradas por una persona (0):

Cuenta: 55 en la cola + 5 bajadas + 0 cerradas = 60
Tu control: sin problemas
```

Los registros enteros de las cinco bajadas. Es lo que muestra `ver.py`, resumido:

- **N-07:**
  - E-407, 00:52:44: `accion` = ingreso, `resultado` = fallido, `origen` = 10.7.1.40.
  - E-461, 00:53:05: `accion` = ingreso, `resultado` = correcto, `origen` = 10.7.1.40.
  - E-417, 02:17:55: `accion` = instalacion, `resultado` = correcto, `objeto` = actualizador-caja.
  - E-430, 04:08:58: `accion` = ingreso, `resultado` = fallido, `origen` = 10.7.1.40.
  - E-440, 05:25:35: `accion` = apertura, `resultado` = correcto, `objeto` = caja.
  - E-450, 06:39:28: `accion` = ingreso, `resultado` = fallido, `origen` = 10.7.1.40.
- **N-23:**
  - E-415, 02:01:00: `accion` = lectura, `resultado` = correcto, `origen` = 10.7.1.5, `objeto` = todas.
  - E-463, 02:38:12: `accion` = copia, `resultado` = terminada, `origen` = 10.7.1.5.
  - E-462, 03:11:20: `accion` = ingreso, `resultado` = correcto, `origen` = 203.0.113.80.
  - E-423, 03:12:06: `accion` = descarga, `resultado` = correcto, `origen` = 203.0.113.80, `objeto` = contratos/.
  - R-1: `tarea` = copia de todas las noches, `horario` = 02:00 a 02:40, `origen` = 10.7.1.5.
- **N-41:**
  - E-433, 04:30:41: `accion` = instalacion, `resultado` = correcto, `objeto` = lector-medidores.
  - E-441, 05:33:50: `accion` = ingreso, `resultado` = fallido, `origen` = 10.7.1.22.
- **N-33:**
  - E-433, 04:30:41: `accion` = instalacion, `resultado` = correcto, `objeto` = lector-medidores.
  - E-441, 05:33:50: `accion` = ingreso, `resultado` = fallido, `origen` = 10.7.1.22.
  - R-3: `tarea` = instalar lector-medidores, `horario` = 04:00 a 05:00.
- **N-15:** los mismos que N-23. El suyo es E-415.

**Parte 5.** `python3 sorteo.py 300 6 30 60 100 150`:

```text
300 bajadas, 6 equivocadas, 5 minutos por revisión
  muestra de  30: no aparece ninguna el 52,8 % de las veces (simulado: 53,0 %). Lleva 2 h 30 min
  muestra de  60: no aparece ninguna el 25,9 % de las veces (simulado: 26,1 %). Lleva 5 h 00 min
  muestra de 100: no aparece ninguna el 8,6 % de las veces (simulado: 8,4 %). Lleva 8 h 20 min
  muestra de 150: no aparece ninguna el 1,5 % de las veces (simulado: 1,4 %). Lleva 12 h 30 min
```

`python3 sorteo.py 300 3 30 60 100 120`:

```text
300 bajadas, 3 equivocadas, 5 minutos por revisión
  muestra de  30: no aparece ninguna el 72,8 % de las veces (simulado: 73,0 %). Lleva 2 h 30 min
  muestra de  60: no aparece ninguna el 51,1 % de las veces (simulado: 51,2 %). Lleva 5 h 00 min
  muestra de 100: no aparece ninguna el 29,5 % de las veces (simulado: 29,4 %). Lleva 8 h 20 min
  muestra de 120: no aparece ninguna el 21,5 % de las veces (simulado: 21,3 %). Lleva 10 h 00 min
```

`python3 sorteo.py 300 6 90 110 120`:

```text
300 bajadas, 6 equivocadas, 5 minutos por revisión
  muestra de  90: no aparece ninguna el 11,5 % de las veces (simulado: 11,4 %). Lleva 7 h 30 min
  muestra de 110: no aparece ninguna el 6,3 % de las veces (simulado: 6,1 %). Lleva 9 h 10 min
  muestra de 120: no aparece ninguna el 4,5 % de las veces (simulado: 4,3 %). Lleva 10 h 00 min
```

> **Fuente:** las lecturas de la parte 1 son de Tsegai, Kantchelian, Yao y Gao, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es), y del National Cyber Security Centre del Reino Unido, [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). El caso, los datos y el laboratorio son propios.
