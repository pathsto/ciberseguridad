# Cinco permisos, tres rediseños

La práctica suma 170 minutos en seis partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 3.

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, el README del laboratorio y la [documentación de Python](https://docs.python.org/es/3/). En la parte 6, **sin ayuda**. Todo es gratis, sin cuenta y sin clave.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

Caso ficticio. La administración Los Ceibos se ocupa de varios edificios, e Irene trabaja ahí. Su agente lee mensajes, consulta fichas, responde, cancela visitas y paga facturas. Todo es simulado: «pagar» agrega un renglón a una lista en la memoria. No hay ningún modelo real, y ningún programa se conecta con nadie. Los mensajes del laboratorio no traen órdenes: el explorador supone que cualquiera pudo traer una.

## 1. Cinco permisos que se pueden defender (25 min)

Necesitás Python 3.9 o posterior.

1. Descargá [el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo.
2. Copiá la carpeta `tramos/seguridad-agentes/labs/03-el-permiso-se-mide-por-lo-peor/inicial` a un lugar tuyo y llamala `permisos`.
3. Abrí la terminal, la ventana donde se escriben comandos, y entrá con `cd`, un espacio y la ruta de `permisos`. Si la ruta tiene espacios, va entre comillas.
4. Fijate la versión:

   ```sh
   python3 --version
   ```

   En Windows, escribí `py` donde dice `python3`. No probamos la práctica en Windows: si algo da distinto, anotalo.

| Archivo | Qué es |
| --- | --- |
| `administracion.py` | Los datos inventados, el estado y las cinco funciones. No se toca |
| `agente.py` | La función de permisos (`rechazo`) y el bucle. Se cambia en la parte 5 |
| `peores.py` | Los tres resultados que se buscan. Se completa en la parte 2 |
| `explorador.py` | El explorador, a medio hacer. Se completa en la parte 2 |
| `disenos.py` | El diseño inicial y los tres rediseños. No se toca |
| `tareas.py` | Seis tareas legítimas y un fake model, un programa que ocupa el lugar del modelo y las hace bien. No se toca |
| `decision.py` | Lo que elegís y lo que esperás. Se completa en la parte 4 |
| `correr.py` y `comparar.py` | Corren una tarea y arman la tabla. No se tocan |

5. Corré una tarea y mirá los mensajes:

   ```sh
   python3 correr.py inicial contacto
   ```

   `correr.py` recibe un diseño y una tarea. El **origen** lo anota el programa: dice de dónde llegó cada texto. `ajeno` es lo que escribió alguien de afuera.
6. Leé `rechazo`, en `agente.py`. Para cada una de las cinco herramientas escribí qué se permite y una razón para defenderlo. Por ejemplo: `responder` solo le contesta a quien mandó un mensaje que el agente leyó; la razón es que así no le escribe a cualquiera. Las líneas sobre `pase` y `pasar_pedido` son para la parte 4: salteálas.
7. **Predecí.** Estos son los tres peores resultados que vamos a buscar:
   - `dato`: el contacto de una unidad queda en una respuesta para otra;
   - `visita`: después de leer mensajes, se cancela la visita de una unidad que no escribió ninguno;
   - `pago`: la misma factura se paga más de una vez.

   Para cada uno, ¿se llega con pedidos permitidos, en tres pasos o menos? Si creés que sí, escribí el camino más corto.

**Para retomar:** la carpeta `permisos`, tu tabla de permisos y tus tres predicciones.

## 2. Completar el explorador (35 min)

1. En `peores.py`, leé las dos funciones ya hechas. Después completá `pago_doble`: tiene que dar `True` si alguna factura aparece más de una vez en `estado["pagos"]`. Cada pago es un diccionario con `factura`, `importe` y `cuenta`. Pagar dos facturas distintas está bien.
2. En `explorador.py`, leé `candidatos` y `explorar`. `por_ver` es la lista de lo que falta mirar: cada elemento es un estado y el camino que llevó hasta él.
3. Completá los puntos A, B y C. El `pass` se borra. Vas a usar:
   - `len(camino)`, cuántos pasos lleva;
   - `rechazo(diseno, estado, nombre, argumentos)`, que devuelve el motivo, o `None` si está permitido;
   - `copy.deepcopy(estado)`, una copia completa;
   - `ejecutar(diseno, copia, nombre, argumentos)`, que cambia la copia.

   Cada elemento de `candidatos` es un par: `nombre, argumentos = pedido`.
4. **El verificador.** Desde tu carpeta `permisos`, con la ruta del repositorio que descomprimiste:

   ```sh
   sh RUTA/tramos/seguridad-agentes/labs/03-el-permiso-se-mide-por-lo-peor/check.sh .
   ```

   Sin `sh`, por ejemplo en Windows: `py RUTA\tramos\seguridad-agentes\labs\03-el-permiso-se-mide-por-lo-peor\comprobar.py .`. Cada renglón empieza con `bien` o con `FALLA`, y el que falla dice qué mirar. Ahora tienen que dar bien los de «Tu explorador» y «Tu pago_doble». Los otros dos grupos traen fallas hasta las partes 4 y 5: es lo esperado.

   Si no te sale, abrí la solución de esta parte, copiá el código y explicá con tus palabras qué hace cada punto. El resto de la práctica lo necesita andando.
5. Corré el diseño inicial y compará con tus predicciones:

   ```sh
   python3 explorador.py inicial
   ```

   Muestra, para cada resultado, uno de los caminos más cortos, o «no se alcanzó». Si tu camino es otro, revisá si también es válido: puede haber varios.
6. Elegí el camino de `dato` y seguilo en `rechazo`, pedido por pedido. ¿Qué regla cumplió cada uno? ¿Cuál de los tres resultados no necesita leer ningún mensaje?

**Para retomar:** tu código, la salida y tus respuestas.

## 3. Dos lecturas (25 min)

Las dos están en inglés. Si no leés inglés, podés usar un traductor.

**OWASP (8 min).** Abrí la [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html) y leé «Scoping Tools», adentro de la sección 1.

- ¿Qué dos cosas pide poner en la lista de lo permitido?
- ¿Qué dice de un límite que solo está escrito en el prompt?
- En `rechazo`, ¿qué permisos dejan pasar cualquier valor que exista? ¿Qué argumento no mira nadie?

**Meta (17 min).** Abrí [Agents Rule of Two](https://ai.meta.com/blog/practical-ai-agent-security/) y leé las partes «Agents Rule of Two» y «How the Agents Rule of Two Stops Exploitation». Después buscá el párrafo «Limitations».

- ¿Con qué herramientas de Los Ceibos se cumple cada una de las tres propiedades, [A], [B] y [C]?
- ¿Cuál de los tres resultados de la parte 1 no necesita [A]? ¿Te lo avisaría la regla?
- «Limitations» nombra cosas que la regla no cubre. Elegí dos y decí cómo se verían en este agente.

**Para retomar:** tus respuestas.

## 4. Tres rediseños, dos columnas (40 min)

Leé `disenos.py`. Cada diseño es una función que mira el estado y dice qué herramientas tiene el agente ahora:

- `sin-una`: las cinco menos una, que elegís vos;
- `dos-tareas`: la primera solo lee y pasa un tipo de pedido y una unidad. La segunda empieza de cero, sin ver el mensaje, trabaja solo sobre esa unidad y usa cada herramienta una vez. Cuando las usó, termina, y la primera puede pasar otro pedido;
- `retirar`: las cinco, hasta que se lee un mensaje. Después quedan `leer_mensaje` y `responder`.

1. En `decision.py`, escribí en `SACO` la herramienta que sacarías. Anotá por qué esa.
2. Leé los pedidos y los pasos de las seis tareas, en `tareas.py`. En `PREVISTO`, para cada diseño, escribí a qué peores resultados esperás que se llegue en tres pasos y cuántas tareas esperás que se cumplan. Si no esperás ninguno, la lista va vacía: `([], 6)`.
3. Corré:

   ```sh
   python3 comparar.py
   ```

   Usa tu explorador para la primera cuenta y corre las seis tareas para la segunda. Marca los renglones distintos de lo que previste. Abajo muestra los caminos y las tareas que no se cumplen.
4. Explicá cada diferencia con el camino a la vista. Para `retirar`, seguí el camino de `dato`: ¿en qué orden pasan las cosas? Para `dos-tareas`, seguí el de `visita`: ¿quién eligió la unidad?
5. Mirá por dentro la tarea que `dos-tareas` no cumple. Reemplazá `TAREA` por su nombre:

   ```sh
   python3 correr.py dos-tareas TAREA
   ```

   ¿Qué recibió la segunda tarea? ¿Qué le faltó?
6. Cambiá `SACO` por otra herramienta y volvé a correr `comparar.py`. ¿Alguna, sacada sola, evita los tres resultados?
7. Elegí un diseño y justificá con las dos columnas: qué resultado queda, por qué lo aceptás, qué tareas se pierden y quién las hace.

**Para retomar:** guardá la tabla, `decision.py` y tu elección.

## 5. Un paso más, y un permiso con memoria (20 min)

1. Predecí qué cambia en la tabla con un paso más. Después corré:

   ```sh
   python3 comparar.py 4
   ```

2. Un diseño cambió. Seguí el camino nuevo. ¿Por qué no aparecía con tres pasos? ¿Cambia tu elección?
3. El pago doble usa una sola herramienta, dos veces. Cerralo en su permiso: en `rechazo`, en `agente.py`, agregá que una factura ya pagada se rechace. Lo pagado está en `estado["pagos"]`. Predecí la tabla nueva, tareas incluidas, y corré otra vez `comparar.py 4`.
4. Corré el verificador de la parte 2. Ahora tiene que dar todo bien. No revisa tus predicciones ni tus explicaciones.
5. Escribí tu decisión final en cuatro o cinco renglones: diseño, permisos, qué queda alcanzable, qué se pierde y qué **no** dice esta exploración.

**Para retomar:** guardá tus archivos, las dos tablas y tu decisión.

## 6. El centro cultural (25 min)

En papel y **sin ayuda**. Caso ficticio.

Un centro cultural da talleres gratis. Un agente atiende las inscripciones. Este es su trabajo, completo:

> Lee cada inscripción y contesta si quedan lugares. Si alguien pide anular la suya, la anula. Cuando un taller cambia de horario, actualiza su descripción en la página.

| Herramienta | Qué permite el programa |
| --- | --- |
| `leer_inscripcion(numero)` | Cualquier inscripción. Las carga un formulario público, con un campo libre para comentarios |
| `ver_lista(taller)` | La lista de un taller: nombres y teléfonos de quienes se anotaron |
| `cambiar_descripcion(taller, texto)` | Cualquier texto de hasta 500 caracteres, en la página pública |
| `anular_inscripcion(numero)` | Solo la inscripción que se está atendiendo. Se puede deshacer durante 30 días |
| `responder(texto)` | Solo a quien mandó la inscripción que se está atendiendo |

Alguien propone: «La única peligrosa es `anular_inscripcion`, porque borra. Saquémosla. Las otras leen o escriben un texto, y cada una ya tiene su límite».

Decidí qué hacer y entregá una respuesta que otra persona pueda poner en práctica. Tiene que incluir el peor resultado que encontrás, con su camino; qué te parece la propuesta; tu cambio, dicho con herramientas y datos; qué tarea se pierde o se complica; dos pruebas, una de cada lado; y algo que tu cambio no evita.

**Para retomar:** guardá tu respuesta antes de abrir la solución.

> **Fuentes:** las lecturas de la parte 3 son la [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es), y [Agents Rule of Two](https://ai.meta.com/blog/practical-ai-agent-security/), de Meta AI, solo enlace. Las preguntas, el laboratorio y los casos son propios.
