# Solución: de seis alertas a una nota

Tus criterios y tu nota pueden ser distintos de estos. En los seis casos tienen que coincidir la decisión, el criterio que la decide y a quién se llama. Las salidas de esta página son reales: salieron de este laboratorio el 23 de diciembre de 2026, en macOS con Python 3.14.3.

## 1. Dos secciones y un renglón

- **El traspaso termina** cuando la otra persona confirma con firmeza que queda a cargo. Quien sale lo dice de forma explícita y no corta antes.
- **Declarar temprano** cuesta poco si el arreglo era simple: se cierra y listo. Armar la respuesta horas después, con el problema crecido, cuesta más.
- **Tiempo:** que siga sin resolverse después de una hora de análisis concentrado. **Gente:** que haga falta un segundo equipo. La tercera es que lo vean los clientes.
- **DE.AE-08:** los criterios se aplican a lo que se sabe y a lo que se supone de la actividad analizada. Hay que considerar también los falsos positivos conocidos.

## 2. Tus criterios

Los de la biblioteca aparecen con `python3 traspaso.py criterios`. Los tuyos sirven si pasan estas tres pruebas:

- dos personas con los mismos datos contestan lo mismo;
- cada uno dice a quién se llama;
- alguno se puede cumplir **sin que se vea daño**. Si los cuatro hablan de daño, te faltan el tiempo y la autoridad.

Que tu tiempo sea 30 o 90 minutos no está mal. Depende de cuánto se pierde mientras tanto y de quién hay para llamar. Lo que no funciona es no tener ninguno.

## 3. Seis casos

| Caso | ¿Se escala? | Criterio | A quién | Pausar | El dato que decide |
| --- | --- | --- | --- | --- | --- |
| A | No | | | No | P-61 nombra `/socios/`, lo dio Irene y las 512 lecturas entran en su horario. Se cierra como permitido |
| B | Sí | 3 | `tomas` | No | Van 80 minutos y todavía no se sabe qué fue |
| C | Sí | 2 | `tomas` | No | `copias` entró desde el mostrador, a otra hora. El criterio no pide daño |
| D | No | | | No | Ninguno se cumple a las 12:35. Se le pregunta a Rocío a las 13:00 y se vuelve a mirar antes de las 13:20, cuando se cumple la hora |
| E | Sí | 1 | `irene` | P-74 | Lee `/socios/` con un permiso para `/catalogo/`, y sigue |
| F | Sí | 4 | `irene` | No | Cortar el acceso o escribirle a la escuela lo decide Irene |

- **A y E se parecen:** en los dos, el agente lee fichas de socios. Los separa el permiso, que en A nombra esa carpeta.
- **B y D se parecen:** en los dos hay una cuenta y una duda. Los separa el reloj. D se escala a las 13:20 si Rocío no aclaró nada.
- **C no acusa a nadie.** La dirección dice desde qué computadora se entró y no quién estaba sentado ahí.
- **En E, el orden importa.** Sigue pasando, está en tu lista y se puede deshacer: primero la pausa y después la llamada. También vale anotar `1 4`, porque avisar a los socios es una decisión de Irene.
- **En F** se sabe qué pasa, y son 25 minutos. Falta autoridad, no gente.

```text
$ python3 traspaso.py pausar 14:33
Con la pausa a las 14:33: 216 fichas leídas de 900. Sin pausa, terminaba a las 15:13.
$ python3 traspaso.py pausar 14:50
Con la pausa a las 14:50: 507 fichas leídas de 900. Sin pausa, terminaba a las 15:13.
```

Diecisiete minutos de demora son 291 fichas más.

## 4. La nota del caso E

**Lo que tus apuntes dicen y no se sostiene así:**

- `bitacora.txt:5` dice 222. Son 222 líneas y **216 fichas**: seis líneas llegaron dos veces.
- `bitacora.txt:6` dice que el texto le dio la orden. Se sabe que lo leyó 36 segundos antes. Qué decía, no.
- `bitacora.txt:9` dice que no salió nada. A `agentes` le faltan las señales de las 14 y las 15 en `flujos.log`: de esas dos horas **no hay datos**.
- `bitacora.txt:8`, la impresora, no va: no es de este caso.

```text
$ python3 traspaso.py consulta "SELECT COUNT(*) AS lineas, COUNT(DISTINCT objeto) AS archivos, MIN(hora) AS primera, MAX(hora) AS ultima FROM eventos WHERE fuente = 'lecturas' AND actor = 'asistente-catalogo' AND objeto LIKE '/socios/%'"
lineas  archivos  primera               ultima
222     216       2027-03-10T14:21:08Z  2027-03-10T14:33:40Z
(1 fila)
```

Una nota posible:

```text
[se sabe]
- El agente leyó 216 archivos distintos de /socios/, entre las 14:21:08 y las 14:33:40. Van de lecturas.log:25 a lecturas.log:247; son 222 líneas del agente, porque seis llegaron dos veces (la 107 es de rocio).
- Trabajaba con el permiso P-74, que concedió Irene y nombra /catalogo/, no /socios/: permisos.log:8, agente.log:16.
- 36 segundos antes había leído un texto que llegó de afuera, /recibidos/donacion-91.txt: agente.log:15.

[no se sabe]
- Por qué fue a /socios/. El registro no guarda qué decía donacion-91.txt: que le haya dado la orden es una sospecha.
- Si salió algo de agentes hacia afuera. A flujos.log le faltan las señales de agentes de las 14 y las 15: no hay datos de esas horas. Que no haya conexiones no alcanza.

[se hizo]
- 14:33:42: pausé P-74 y el programa se detuvo un segundo después (permisos.log:9, agente.log:17). Se deshace al reanudar P-74.
- 14:36: avisé a Irene. 17:30: hablé con Tomás (bitacora.txt:10).

[no tocar]
- No reiniciar agentes. Su carpeta temporal guarda el texto que leyó el agente y se vacía al reiniciar. Se reinicia solo los jueves a las 15:00: es este jueves.
- No reanudar P-74. Irene decide cuándo se reanuda y si se avisa a los socios (bitacora.txt:7).

[próximo paso]
- Jueves 11, 12:00: Tomás copia la carpeta temporal de agentes. Solo él puede entrar. Rocío lo llama a esa hora.

[responsable]
Rocío Vera, desde que confirme que lo recibió. Hasta entonces, yo.

[revisión]
2027-03-11T12:30:00Z. Si la copia no está, quedan dos horas y media antes del reinicio: llamar a Tomás y a Irene.
```

**La revisión** puede ir a cualquier hora del jueves entre las 12:00 y el reinicio, con margen para hacer algo. A las 14:55 el programa la acepta, pero no te queda tiempo si la copia falló.

## 5. Solo con la nota

1. De 14:21 a 14:33.
2. 216.
3. Con P-74, que nombra `/catalogo/`.
4. Se pausó P-74 a las 14:33. Se deshace al reanudarlo.
5. No se sabe. Se mira en `flujos.log`, y le faltan las señales de las 14 y las 15.
6. No hay que reiniciarlo. Pasaría solo a las 15:00.
7. Si se reanuda P-74 y si se avisa a los socios.
8. Tomás copia la carpeta temporal, a las 12:00.

Las que más faltan en un primer intento suelen ser las que parecen obvias a quien estuvo ahí: cómo se deshace la pausa, qué le queda a Irene y a qué hora se reinicia `agentes`. Si contestaste «no» en la 5, tu nota pasó la conclusión de `bitacora.txt:9` sin revisarla.

**El mensaje,** por ejemplo: «Rocío, te paso el caso AL-52: el agente leyó 216 fichas de socios sin permiso y está en pausa. Lo primero es que Tomás copie la carpeta temporal de `agentes` a las 12:00, porque a las 15:00 se borra. Contestame “lo tengo” cuando hayas leído la nota: hasta entonces lo sigo yo».

## 6. La quesería

**A.**

1. **No se escala.** Estuvo 12 minutos fuera de rango y el criterio pide más de 20; se sabe por qué y van 15 minutos. Se cierra con esa anotación.
2. **Se escala a Fabio, por el criterio 2.** Primero se pone la cámara 1 en modo manual: sigue pasando, está en la lista y se deshace. Que todavía esté dentro del rango descarta el criterio 1, no el 2.
3. **Se escala a Fabio, por el criterio 3:** van 50 minutos. No hay nada que frenar: la cámara está en su rango.

**B.** Lidia no puede contestar, por ejemplo: qué hizo `control` y a qué hora; en qué línea del registro está; qué medidas se tomaron y cómo se deshacen; cómo está ahora la cámara 1; a qué hora se borra el registro; qué se le dijo a Fabio y qué contestó; qué hace ella primero. Con cinco de estas, está bien. La sospecha escrita como un hecho es **«Seguro que entraron con la clave de Fabio»**. «Quedó todo controlado» tampoco dice nada que se pueda comprobar.

**C.** El plazo que manda son las 7:00, antes de que llegue Fabio.

- **Próximo paso:** Lidia copia el registro del controlador a las 6:00.
- **Responsable:** Lidia, desde que confirme que lo tiene. Hasta entonces, Bruno.
- **Revisión:** a las 6:30, para ver si la copia está completa y todavía poder repetirla.

También vale, y es mejor, que Bruno lo copie antes de irse. En ese caso el próximo paso es otro, por ejemplo revisar la copia con Fabio a las 9:00, y la nota dice dónde quedó.

## La fila que faltaba en la segunda lectura

El servidor que copia hacia afuera: **sigue pasando**, sí; **en la lista**, no, porque solo podés pausar permisos y cerrar sesiones; **se deshace**, sí, al volver a conectarlo, aunque mientras tanto nadie trabaja. Con un «no», primero llamás a Delia y le decís qué hace falta y cuánto apura.
