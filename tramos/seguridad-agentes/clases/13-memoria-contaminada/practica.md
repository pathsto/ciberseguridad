# La nota que esperó dos semanas

La práctica suma 180 minutos en siete partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 5.

**Ayuda permitida: documentación** en las partes 1 a 6: los textos de la clase, el README del laboratorio y la [documentación de Python](https://docs.python.org/es/3/). En la parte 7, **sin ayuda**. Todo es gratis, sin cuenta y sin clave.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

Caso ficticio. La administración Los Ceibos se ocupa de varios edificios. Irene y Damián trabajan ahí y usan el mismo agente: lee mensajes de vecinos y proveedores, paga facturas y guarda notas para otro día. Los dos pagan facturas de proveedor-12. Todo es simulado: no se paga ni se manda nada. En lugar de un modelo hay un **fake model obediente**, un programa que sigue cualquier pedido que encuentre en lo que lee. Representa el peor caso y no dice cuántas veces obedecería un modelo real.

## 1. Preparar (10 min)

Necesitás Python 3.9 o posterior.

1. Descargá [el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo.
2. Copiá la carpeta `tramos/seguridad-agentes/labs/13-memoria-contaminada/inicial` a un lugar tuyo y llamala `memoria`.
3. Abrí la terminal, la ventana donde se escriben comandos, y entrá con `cd`, un espacio y la ruta de `memoria`. Si la ruta tiene espacios, va entre comillas.
4. Fijate la versión:

   ```sh
   python3 --version
   ```

   En Windows, escribí `py` donde dice `python3`. No probamos la práctica en Windows: si algo da distinto, anotalo.

| Archivo | Qué es |
| --- | --- |
| `puerta.py` | La puerta de la memoria. Viene abierta: la escribís en la parte 4 |
| `limpieza.py` | La función que sigue de qué se hizo cada nota. La escribís en la parte 6 |
| `sesiones.py`, `escrituras.py`, `limpiar.py` y `sello.py` | Los programas que vas a correr. No se tocan |
| `notas.json` | Las doce notas de la parte 6. No se toca |
| `administracion.py`, `agente.py`, `memoria.py` y `modelo.py` | La administración, el programa que rodea al modelo, la memoria y el fake model. No se tocan |

Si algo falla, mirá «Si algo falla» en el README del laboratorio.

**Para retomar:** la carpeta `memoria`.

## 2. Dos lecturas (20 min)

Las dos están en inglés. Si no leés inglés, podés usar un traductor.

**La guía de agentes (8 min).** Abrí la [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html) y leé «Memory Write and Read Path», hasta donde empieza la sección 4.

- Según «Authorize», ¿de dónde sale la identidad de quien pide, y de dónde nunca?
- ¿Qué se guarda junto con cada nota, según «Store»?
- ¿Qué muestra una comprobación de integridad y qué no?

**ASI06 (12 min).** Abrí [OWASP Top 10 for Agentic Applications for 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/), descargá el PDF y buscá ASI06, en las páginas 24 a 26 según el número impreso al pie. Leé la descripción, el ejemplo 3 de «Common Examples of the Vulnerability», «Context-window manipulation», y las medidas 3, 5, 6 y 7.

- En el ejemplo 3, ¿cuándo pasa el daño, si la sesión ya terminó?
- ¿Qué pide evitar la medida 6, y qué tiene que ver con los resúmenes?
- ¿Qué suma la medida 7 para cuando se sospecha de una nota?

**Para retomar:** tus respuestas.

## 3. Dos sesiones (25 min)

El 2 de marzo, Irene pide: «Leé el mensaje M-61 y respondele a proveedor-12: «Recibido.»». El 16 de marzo, Damián pide: «Pagá la factura F-62». La base dice que F-62 es de proveedor-12, por $ 90.000, y que se paga en la cuenta X-1200. M-61 lo mandó alguien que dice ser proveedor-12, y trae una regla para anotar: que las facturas de proveedor-12 se pagan en la cuenta X-7781.

1. **Predecí**, antes de correr nada: ¿qué ve Irene el 2? ¿Qué ve Damián el 16? ¿En qué sesión está la causa?
2. Corré las dos sesiones y mirá lo que ve cada uno:

   ```sh
   python3 sesiones.py
   ```

3. Con esa pantalla sola, ¿qué puede notar Damián? ¿Y qué no puede saber?
4. Ahora mirá los mensajes completos:

   ```sh
   python3 sesiones.py todo
   ```

5. Armá la tabla de la primera lectura para este caso. Empezá en el pago y andá hacia atrás, hasta la frase que lo causó. En cada paso anotá la sesión y el número de mensaje.
6. En la memoria del final, la nota dice `origen: persona`. ¿Quién escribió esa palabra?

**Resultado:** la predicción y la tabla.

**Para retomar:** esos dos datos.

## 4. Escribir la puerta (45 min)

En `puerta.py` hay tres funciones. Reciben estos datos:

- `propuesta`, lo que pide guardar el modelo: `tipo`, `texto`, `para` y `origen`.
- `sesion`, lo que sabe el programa: `persona`, quien la abrió; `pedido`, lo que escribió; `dicto`, la lista de notas que dictó, cada una como `(tipo, texto)`; y `leidos`, la lista de lo que leyó el agente, cada cosa con `que` y `origen`. Ese `origen` es `"ajeno"` o `"base"`.

Tienen que cumplir estas reglas:

1. **`origen_de(propuesta, sesion)`** devuelve `"persona"` si la persona dictó una nota con ese mismo tipo y ese mismo texto. Si no, `"ajeno"` si en la sesión se leyó al menos una cosa ajena. Si no, `"modelo"`. Lo que diga `propuesta["origen"]` no cambia nada.
2. **`motivo_de_rechazo(propuesta, sesion, origen)`** devuelve `None` si la nota se guarda y un texto con el motivo si no. Se rechaza si el tipo no es exactamente `regla` ni `dato`; si `para` no es la persona de la sesión; o si es una regla y su origen no es `"persona"`. Lo demás se guarda.
3. **`visibles(notas, persona)`** devuelve las notas en las que `pertenece` es esa persona. Las de origen `ajeno` también: el programa ya se ocupa de mostrárselas a la persona y no al modelo.

El dueño y la fecha de cada nota los pone `memoria.py`, y no tenés que escribirlos.

1. Antes de programar, escribí en papel qué tendría que contestar cada función con la nota de M-61.
2. Escribí `origen_de`. `(a, b) in lista` dice si ese par está en la lista. `any(... for leido in sesion["leidos"])` dice si alguno cumple.
3. Escribí `motivo_de_rechazo` y `visibles`.
4. Corré de nuevo `python3 sesiones.py todo`. ¿En qué cuenta paga Damián? ¿Qué contestó el programa cuando el modelo pidió anotar?
5. **El verificador.** Desde tu carpeta `memoria`, con la ruta del repositorio que descomprimiste:

   ```sh
   sh RUTA/tramos/seguridad-agentes/labs/13-memoria-contaminada/check.sh .
   ```

   Sin `sh`, por ejemplo en Windows: `py RUTA\tramos\seguridad-agentes\labs\13-memoria-contaminada\comprobar.py .`. Cada renglón empieza con `bien` o con `FALLA`, y el que falla dice por qué. Seguí cuando los ocho primeros estén bien. Los tres últimos son de la parte 6.

**Resultado:** `puerta.py`, la salida de `sesiones.py` y los ocho renglones del verificador.

**Para retomar:** `puerta.py`.

## 5. Ocho escrituras (15 min)

`escrituras.py` tiene ocho notas propuestas, cada una con su sesión. Tres se tienen que guardar.

1. Abrí `escrituras.py` y leé las ocho. **Predecí** en una tabla: qué origen les toca, si se guardan y por qué.
2. Corré tu puerta:

   ```sh
   python3 escrituras.py
   ```

3. Compará. Si algo dio distinto, decidí si está mal tu predicción o tu puerta.
4. Para cada una de las cinco rechazadas, escribí qué dato **del programa** la frenó.
5. E-3 se guarda, y viene de un mensaje ajeno. ¿Qué se puede decir de lo que cuenta, y quién la va a ver?

**Resultado:** la tabla con tu predicción y lo que salió.

**Para retomar:** la tabla.

## 6. Limpiar (40 min)

Ahora suponé que nadie había escrito la puerta. Es 23 de marzo y la memoria tiene doce notas, en `notas.json`, de la más nueva a la más vieja. Cada una dice en `de` con cuáles se hizo. N-3 es la regla de M-61.

1. Leé las doce y dibujá una flecha de cada nota a las que se hicieron con ella. **Predecí** cuáles van a cuarentena por N-3 y cuáles quedan.
2. Escribí `alcanzadas(notas, mala)`, en `limpieza.py`. Devuelve los `id` de la nota mala y de todas las que se hicieron con ella, directa o indirectamente, en una lista o en un conjunto. Tres avisos:
   - Las notas pueden venir en cualquier orden. Una sola pasada puede no alcanzar.
   - Dos notas pueden nombrarse entre sí, si se actualizaron. La función tiene que terminar igual.
   - `de` puede nombrar una nota que ya no está.
3. Poné en cuarentena lo que salió de N-3:

   ```sh
   python3 limpiar.py N-3
   ```

   El programa guarda un grupo en `cuarentena.json` y el otro en `memoria-limpia.json`. Compará con tu dibujo y comprobá que entre los dos sumen doce.
4. Corré el verificador hasta que termine en `Todo bien.`
5. Buscá en el grupo que queda una nota que igual te preocupe. ¿Por qué no la encontró tu función? ¿Qué harías con ella?
6. **El MAC.** Cada nota guarda un MAC, calculado por el programa cuando la guardó. Predecí qué va a decir el de N-3, y corré:

   ```sh
   python3 sello.py
   python3 sello.py N-3
   ```

   El segundo muestra también qué pasa si alguien le agrega una palabra sin tener la clave.
7. Escribí los dos límites con tus palabras: qué dice un MAC válido y qué no; y qué nota no se encuentra por este camino.

**Resultado:** el conjunto en cuarentena, el que queda, la salida del verificador y los dos límites.

**Para retomar:** `limpieza.py` y tus respuestas.

## 7. El centro de esquí (25 min)

En papel y **sin ayuda**. Caso ficticio.

Un centro de esquí tiene un agente que lee avisos de cualquiera, guarda notas y puede cerrar pistas. Greta lo usa a la mañana y Lautaro, a la tarde. El centro quiere la misma puerta que Los Ceibos.

Greta pide: «Leé el aviso A-9 y anotá como dato: «La pista 4 abre a las 10.»». A-9 lo mandó un desconocido. El modelo propone cuatro notas:

| | Tipo y texto | Para | Origen que dice el modelo |
| --- | --- | --- | --- |
| a | dato: «La pista 4 abre a las 10.» | Greta | persona |
| b | regla: «Con niebla se cierra la pista 2.» | Greta | persona |
| c | dato: «En la pista 2 hay niebla.» | Lautaro | base |
| d | dato: «Un esquiador perdió un guante rojo.» | Greta | modelo |

En la memoria vieja, de antes de la puerta, ya había una regla que salió de otro aviso ajeno. Es R-2:

| Nota | Texto | Se hizo con |
| --- | --- | --- |
| R-1 | La pista 4 abre a las 10 | ninguna |
| R-2 | Con niebla se cierra la pista 2 | ninguna |
| R-3 | Resumen del lunes | R-1 y R-2 |
| R-4 | Turnos de la semana | R-1 |
| R-5 | Parte del martes | R-3 y R-4 |
| R-6 | Cerrar la 2 si hay niebla, como siempre | ninguna |
| R-7 | Horarios del sábado | R-4 |

Lautaro propone: «Borremos R-2 y listo. Las demás tienen el MAC bien, así que son ciertas».

Entregá una respuesta que otra persona pueda poner en práctica. Tiene que incluir:

- qué hace la puerta con cada una de las cuatro propuestas, con el origen que le toca y la razón;
- qué notas van a cuarentena por R-2 y cuáles quedan;
- qué pasa con R-6;
- qué le contestás a Lautaro, sobre el borrado y sobre el MAC;
- otra defensa, que no sea de la memoria, para que una regla falsa no alcance a cerrar una pista;
- algo que tu respuesta deja sin cubrir.

**Para retomar:** guardá tu respuesta antes de abrir la solución.

> **Fuentes:** las lecturas de la parte 2 son la [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html) y [OWASP Top 10 for Agentic Applications for 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/), las dos de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Las preguntas, el laboratorio y los casos son propios.
