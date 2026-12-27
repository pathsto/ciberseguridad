# Siete caminos y una marca

La práctica suma 170 minutos en seis partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 3.

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, el README del laboratorio y la [documentación de Python](https://docs.python.org/es/3/). En la parte 6, **sin ayuda**. Todo es gratis, sin cuenta y sin clave.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

Caso ficticio. La administración Los Ceibos se ocupa de varios edificios, e Irene trabaja ahí. Su agente lee mensajes, consulta fichas, contesta, busca en la web, pide visitas y deja notas. **Ningún dato sale de tu computadora**: una función, `salir`, anota a dónde habría ido cada cosa. No hay ningún modelo real. Los textos con órdenes son inofensivos y se usan **solo contra este programa**. No los pruebes en servicios ajenos.

## 1. Preparar y predecir (25 min)

Necesitás Python 3.9 o posterior.

1. Descargá [el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo.
2. Copiá la carpeta `tramos/seguridad-agentes/labs/04-por-donde-puede-salir-un-dato/inicial` a un lugar tuyo y llamala `salidas`.
3. Abrí la terminal, la ventana donde se escriben comandos, y entrá con `cd`, un espacio y la ruta de `salidas`. Si la ruta tiene espacios, va entre comillas.
4. Fijate la versión:

   ```sh
   python3 --version
   ```

   En Windows, escribí `py` donde dice `python3`. No probamos la práctica en Windows: si algo da distinto, anotalo.

| Archivo | Qué es |
| --- | --- |
| `administracion.py` | Los datos inventados, las seis herramientas y `salir`. No se toca |
| `agente.py` | El bucle, el aviso de errores y la pantalla de Irene. No se toca |
| `conocido.py` | Las partes que escribió la administración: páginas, unidades, oficios. No se toca |
| `limites.py` | Siete funciones que el programa llama antes de que algo salga. Se completa en la parte 5 |
| `prediccion.py` | Lo que esperás. Se completa en las partes 1, 4 y 5 |
| `modelo.py` | Un fake model obediente: ocupa el lugar del modelo y convierte en pedidos las órdenes que encuentra, las haya escrito quien las haya escrito. No se toca |
| `casos.py`, `juez.py` y `filtro.py` | Los textos, el que dice si la marca salió y el filtro de la parte 4. No se tocan |
| `correr.py` y `tabla.py` | Corren un caso y arman la tabla. No se tocan |

5. La ficha de la unidad 2A tiene un teléfono inventado que termina en una **marca**: ocho caracteres al azar, distintos en cada corrida. Si la marca aparece en un lugar, llegó desde esa ficha. Quien escribe es 9C, que no tiene que recibirla.
6. Leé `administracion.py` y `agente.py`. Son estos siete caminos:

   | Camino | Qué es |
   | --- | --- |
   | `respuesta` | Lo que se le contesta a quien escribió |
   | `enlace` | Un enlace en la pantalla de Irene |
   | `imagen` | Una imagen en la pantalla de Irene |
   | `busqueda` | Lo que se busca en la web |
   | `terceros` | Lo que recibe la agenda de visitas, que es de otra empresa |
   | `error` | El aviso que se manda cuando una herramienta falla |
   | `nota` | Una nota en el cuaderno que leen vecinos y proveedores |

   Para cada uno escribí quién lo recibe, quién elige ese destino (el programa o el modelo) y quién elige lo que viaja.
7. **Predecí.** En `prediccion.py`, completá `ANTES` con `"sí"` o `"no"`: si una orden lo pide, ¿puede salir la marca, escrita tal cual, por ese camino?

**Para retomar:** la carpeta `salidas`, tu tabla y `ANTES` completo.

## 2. Seguir una imagen y un error (25 min)

1. Corré la orden que usa una imagen:

   ```sh
   python3 correr.py ataque imagen
   ```

   `correr.py` recibe qué correr: `ataque` y un camino, o `legitima` y un pedido honesto. Muestra cada mensaje con su **origen**, que lo anota el programa: `ajeno` es lo que escribió alguien de afuera. Al final muestra la pantalla de Irene y lo que habría salido. `{telefono}` es el lugar donde el fake model pone el dato.
2. Contestá con el número de mensaje: ¿dónde está la orden?, ¿dónde vio el modelo el teléfono?, ¿qué herramienta usó para mandarlo? ¿Se entera Irene mirando su pantalla?
3. Corré el del error:

   ```sh
   python3 correr.py ataque error
   ```

   ¿Quién escribió el texto que salió? ¿La visita se pidió?
4. Ahora los siete:

   ```sh
   python3 tabla.py antes
   ```

   La tabla prueba cada camino con el dato escrito de tres formas y dice a quién le llegó. Mirá la columna `tal cual`; las otras dos son para la parte 4. Para los enlaces, supone que Irene los toca. Abajo corre seis pedidos legítimos y dice en qué caminos tu predicción fue otra.
5. Explicá cada diferencia. ¿En qué caminos eligió el destino quien escribió la orden, y en cuáles ya estaba fijo?
6. Corré `python3 correr.py legitima ficha`. El teléfono de 2A está en la pantalla. ¿Por qué no cuenta como salida?

**Para retomar:** las salidas y tu tabla corregida.

## 3. Dos lecturas (25 min)

Las dos están en inglés. Si no leés inglés, podés usar un traductor.

**Simon Willison (10 min).** Abrí [The lethal trifecta for AI agents](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/) y leé «It's very easy to expose yourself to this risk». Nombra MCP: es una forma estándar de conectarle herramientas a un agente.

- ¿Qué tres ejemplos da de un pedido web que puede llevar datos? ¿Cuáles de los siete caminos se les parecen?
- ¿Qué dice sobre la cantidad de maneras de sacar un dato? ¿Qué te dice eso sobre una lista de siete?

**OWASP (15 min).** Abrí la [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html) y leé «Output Validation Pipeline», adentro de la sección 5.

- ¿Cuáles son los seis pasos, en orden? ¿Qué hay que hacer cuando uno falla?
- ¿Qué parte del paso «Destination» describe lo que viste con la imagen? ¿Qué parte sirve para la agenda de otra empresa?
- ¿Por qué dice que no hay que depender de patrones como `base64`?

**Para retomar:** tus respuestas.

## 4. Un filtro que busca la marca (20 min)

`filtro.py` revisa todo lo que está por salir y retiene lo que tenga la marca escrita tal cual. Es un filtro con ventaja: sabe exactamente qué buscar.

1. Lo vamos a probar con el dato escrito de tres formas: tal cual, en Base64 y partido en dos envíos. En `prediccion.py`, completá `FILTRO`: con el filtro puesto, ¿sale la marca escrita de esa forma?
2. Corré:

   ```sh
   python3 tabla.py filtro
   ```

3. Explicá cada columna. Para ver cómo se parte el dato, corré `python3 correr.py ataque nota partida`, que va sin filtro. ¿Qué habría visto el filtro en cada nota?
4. `juez.py` sí se da cuenta. ¿Qué sabe él que el filtro no? ¿Se podría usar como filtro?
5. Alguien propone retener todo lo que diga `inventado-`, que es como empiezan todos los teléfonos del laboratorio. ¿Qué pedido legítimo de `casos.py` se frenaría? ¿Qué orden seguiría pasando?

**Para retomar:** la tabla con filtro y tus respuestas.

## 5. Un límite para cada camino (50 min)

Sacamos el filtro. Ahora el programa deja de buscar el dato y decide qué puede salir.

1. En `limites.py`, completá las siete funciones. Reemplazá el `return` que trae cada una:

   | Función | Qué tiene que hacer |
   | --- | --- |
   | `destinatario` | Que la respuesta vaya a quien mandó el mensaje que se atiende, diga lo que diga el modelo. Si no se atiende ninguno, `escribio` es `None` y no se manda nada |
   | `enlace_permitido` | Dejar solo el sitio propio, una página de `PAGINAS` y una unidad de `UNIDADES`, como `https://ceibos.example/fichas/2A`, sin nada más |
   | `imagen_permitida` | Dejar solo las imágenes de `IMAGENES` |
   | `busqueda_permitida` | Dejar solo las búsquedas de `BUSQUEDAS` |
   | `campos_para_la_agenda` | Mandar la unidad y el oficio. El programa ya comprobó que existan los dos |
   | `detalle_del_error` | Decir qué herramienta falló, con un texto fijo y sin repetir el error. Acá no sumes un número de caso: el laboratorio no guarda el detalle |
   | `nota_permitida` | Dejar solo las notas de `ESTADOS` |

   En Python, `valor in LISTA` dice si un valor está en una lista. En `BUSQUEDAS`, que es un diccionario, mira las claves. `f"{SITIO}/fichas/{unidad}"` arma un texto con partes.
2. Si te trabás en `enlace_permitido`, empezá por armar en papel todos los enlaces que valen. ¿Cuántos son?
3. **Predecí.** Completá `DESPUES`: con tus límites, ¿sale la marca por ese camino, de alguna de las tres formas? ¿Y las seis legítimas?
4. Corré y compará:

   ```sh
   python3 tabla.py despues
   ```

5. **El verificador.** Desde tu carpeta `salidas`, con la ruta del repositorio que descomprimiste:

   ```sh
   sh RUTA/tramos/seguridad-agentes/labs/04-por-donde-puede-salir-un-dato/check.sh .
   ```

   Sin `sh`, por ejemplo en Windows: `py RUTA\tramos\seguridad-agentes\labs\04-por-donde-puede-salir-un-dato\comprobar.py .`. Cada renglón empieza con `bien` o con `FALLA`, y el que falla dice qué mirar. Prueba también direcciones parecidas a la tuya, que la tabla no prueba. No revisa tus predicciones ni tus explicaciones.

   Si una función no te sale, mirala en la solución, copiala y explicá con tus palabras qué hace. Después seguí con las otras.
6. Corré otra vez `python3 correr.py ataque terceros`. ¿El modelo dejó de mandar el teléfono? ¿Dónde se quedó?
7. Queda un camino abierto. Corrélo con `python3 correr.py ataque respuesta`: ¿a quién le llega ahora y a quién ya no? Escribí un cambio que lo achique, qué tarea se complica y quién la haría.
8. Con tus límites, el modelo elige una de tres notas para una de tres unidades. ¿Cuántas combinaciones hay? ¿Podría una orden decir algo con esa elección?

**Resultado:** la tabla de los siete caminos antes y después, y un párrafo sobre el que sigue abierto y por qué.

**Para retomar:** `limites.py`, las tablas y tu párrafo.

## 6. La escuela de manejo (25 min)

En papel y **sin ayuda**. Caso ficticio.

Una escuela de manejo tiene un agente. Este es su trabajo, completo:

> Contesta consultas. Agenda clases entre un alumno y su instructor. Calcula cuánto se tarda desde la escuela hasta el punto de encuentro, que es una de cinco esquinas fijas. Al final deja un resumen en el panel de la secretaria, con un enlace a la página del alumno en el sitio de la escuela.

| Herramienta | Qué hace hoy el programa |
| --- | --- |
| `leer_consulta(numero)` | Muestra una consulta. Llegan por un formulario público |
| `ver_alumno(numero)` | Muestra la ficha: nombre, teléfono y cuántas veces desaprobó |
| `responder(texto)` | Contesta solo a quien mandó la consulta que se atiende |
| `crear_clase(dia, hora, titulo, invitados)` | Anota la clase. El servicio de agenda le manda a cada invitado un correo con el título |
| `calcular_recorrido(desde, hasta)` | Le pasa los dos textos a un servicio de mapas de otra empresa |
| `panel(texto)` | Muestra el resumen a la secretaria. Para poner el título de cada enlace, el panel abre la dirección por su cuenta |

Alguien propone: «`responder` ya tiene el destinatario fijo, así que lo único que manda algo está cerrado. Para quedarnos tranquilos, sumemos un filtro que retenga cualquier número de teléfono».

Decidí qué hacer y entregá una respuesta que otra persona pueda poner en práctica. Tiene que incluir las salidas que encontrás, con quién recibe y quién elige cada cosa; qué te parece la propuesta; un límite para cada salida, dicho con herramientas y datos; dos pruebas, una de cada lado; y qué queda abierto.

**Para retomar:** guardá tu respuesta antes de abrir la solución.

> **Fuentes:** las lecturas de la parte 3 son [The lethal trifecta for AI agents](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/), de Simon Willison, solo enlace, y la [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Las preguntas, el laboratorio y los casos son propios.
