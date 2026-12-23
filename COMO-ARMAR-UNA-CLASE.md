# Cómo armar una clase

Cualquiera puede sumar una clase a este camino, o mejorar una que ya existe, sin pedirle permiso a nadie: se arma siguiendo estas reglas y se propone por pull request.

Para armar un desafío, la tarea con la que se demuestra que se domina una unidad, mirá [DESAFIOS.md](DESAFIOS.md).

Las reglas existen por una razón: **una clase de Paths To tiene que formar pensamiento propio, no delegarlo en un modelo**. Por eso la forma está fija y el validador la controla; lo que un programa no puede juzgar lo mira una revisión independiente. En la sección 8 está qué controla cada uno.

## 1. Dónde va cada cosa

Todo el material del camino está en este repo. La app que lo muestra, los esquemas y el validador están en [pathsto/app](https://github.com/pathsto/app).

```
camino.json                   # los tramos, su orden y sus correlativas
tramos/<id>/
  tramo.json                 # título, objetivo y lista de clases
  recursos.json                # videos y artículos externos, con su licencia
  clases/<NN-nombre-corto>/
    clase.json                 # los pasos de la clase, en orden
    lectura.md                 # o lectura-1.md, lectura-2.md... si la lectura va en bloques
    chequeo-1.json             # opcional: preguntas cortas después de un bloque de lectura
    practica.md
    solucion-practica.md       # opcional, se muestra recién después de escribir lo propio
    error.md
    error-solucion.md
    autoevaluacion.json
    entrega.md                 # plantilla de lo que se entrega
  evaluacion/                  # kit para comprobar el tramo sin profesor y prompt para validar el proyecto (DESAFIOS.md, sección 10)
  labs/<NN-nombre-corto>/      # opcional: laboratorio que corre en la máquina de quien estudia
    README.md
    check.sh
    probar.sh
    ...
```

- `<id>` es el `id` del tramo en `camino.json`, por ejemplo `intro-seguridad`. Un tramo sin carpeta en `tramos/` figura en el plan como planificado.
- Los tramos con `"desde": "pathsto/base"` en `camino.json` son comunes a varios caminos: su carpeta está en [pathsto/base](https://github.com/pathsto/base), con la misma estructura, y sus clases se proponen allá.
- Lo que usa un tramo queda adentro de su carpeta: sus rutas no salen de ahí.
- Los JSON no necesitan `$schema`: el validador sabe qué esquema le toca a cada archivo por su nombre.
- `NN` es el número de la clase con dos dígitos (`01`, `02`...). El `id` de la clase es `<id del tramo>/<NN>`, por ejemplo `intro-seguridad/01`.
- Las carpetas de clases y laboratorios y los archivos de una clase van en minúsculas, sin acentos ni espacios.
- Todas las clases del plan figuran en `tramo.json` con su `numero` y su `titulo`. La que todavía no está escrita no lleva `carpeta`. Cuando la armes, agregale `"carpeta": "NN-nombre-corto"`: sin eso no se publica.

## 2. Los pasos de una clase

`clase.json` es una lista ordenada de pasos. El sitio los muestra de a uno, una pantalla por paso, y no deja completar un paso sin haber hecho el anterior. Los tipos son estos, y salen de las reglas contra la delegación del pensamiento:

| Paso | Obligatorio | Para qué | Campos |
|---|---|---|---|
| `pregunta_previa` | Sí, y **primero** | Pensar antes de leer. Lo que escribís queda guardado para compararlo al final | `texto`, `sin_ia: true` |
| `lectura` | Sí, antes de la práctica. Puede haber varias | El texto de la clase, propio o adaptado con su fuente. En bloques cortos, cada uno seguido de un chequeo (sección 3) | `archivo` |
| `recurso` | No | Un video o artículo externo de `recursos.json`, con para qué verlo y, si es video, qué tramo | `ref`, `para_que`; opcionales: `desde`, `hasta` |
| `practica` | Sí | Hacer algo concreto, a mano | `archivo`; opcionales: `entrega`, `solucion`, `lab`, `verifica` |
| `error_plantado` | Sí | Un texto o código con fallas escondidas que hay que encontrar. Entrena a no creer algo solo porque suena bien | `archivo`, `solucion`; opcional: `pista` |
| `autoevaluacion` | Sí. Puede haber varias | Preguntas con explicación que se ve recién después de contestar. Se usa también para el repaso del principio y los chequeos entre bloques (sección 3) | `archivo`, `sin_ia: true` |
| `entrega` | Sí, una sola y **última** | Lo que queda en el progreso, con el informe de verificación | `plantilla`; opcional: `va_a: "progreso"` |

Además, todos los pasos llevan:

- `id`: un nombre corto en minúsculas, único dentro de la clase (`previa`, `lectura`, `inventario`). **No lo cambies después de publicar**: el progreso de cada persona se guarda con ese `id`.
- `titulo`: opcional, lo que se lee en la cabecera del paso.

En la autoevaluación:

- Si la clase tiene varios pasos `autoevaluacion`, **el `id` de cada pregunta tiene que ser único en toda la clase**, no solo en su archivo: el progreso guarda cada respuesta por clase y por `id` de pregunta. Usá un prefijo por paso (`rep-1`, `c1-1`, `final-1`).

En la práctica:

- `entrega: true` agrega un campo para que la persona escriba su resultado. Sin eso, solo hay un botón para marcarla como hecha.
- `solucion` es una resolución de referencia. El sitio la muestra recién después de guardar el resultado, así que pide `entrega: true`.
- En `tramo.json` y en cada `clase.json` publicada, indicá qué conviene `saber_antes` (capacidades y de dónde salen), qué se va a `entender` (según la evaluación) y, si hay práctica, qué se puede `construir`. En `construir`, escribí `que` y cómo `comprobar` el resultado con una referencia y un caso que permita detectar un error. Traducí los tres campos en el archivo `.en.json`. Ver [formato](https://github.com/pathsto/app/blob/main/docs/formato.md).
- `lab` es la carpeta del laboratorio (`labs/01-que-se-protege`) y `verifica`, el script que dice si se resolvió (`labs/01-que-se-protege/check.sh`). Las dos rutas son relativas al tramo y van juntas.

La clase también puede tener una `bibliografia`: la lista de obras de la clase, cada una con su ficha en `recursos.json`. Cada obra lleva `ref` (el `id` de la ficha), `grupo` (`base` o `profundizar`) y `para_que` (una línea propia de para qué sirve). El sitio la muestra junto a los objetivos, en «Sobre esta clase», al final de los pasos, en dos listas: "Para empezar" (`base`) y "Para profundizar". Por ejemplo:

```json
"bibliografia": [
  { "ref": "plan", "grupo": "base", "para_que": "La guía de la que sale el inventario de activos de la lectura." },
  { "ref": "riesgo", "grupo": "profundizar", "para_que": "La introducción completa del NIST, para ver cómo se combinan probabilidad e impacto." }
]
```

La clase puede tener una `decision`: la pregunta que quien estudia contesta antes de leer, sin buscar y sin nota. Es una pregunta de opción que la clase ya trae en un chequeo posterior a una lectura, y vuelve ahí, donde se compara lo elegido con lo que se respondió después de leer. Sin el campo, la clase no tiene decisión; con `false`, tampoco, y queda dicho que se pensó. Va en `clase.json`, no en la traducción. Por ejemplo:

```json
"decision": { "paso": "chequeo-1", "pregunta": "c1-2" }
```

Cómo elegir la pregunta está en la sección 3, en "Los chequeos". La regla completa está en `docs/decision.md`, en el repo de la app.

La clase también tiene un `estado`: `borrador` mientras se escribe, `revisada` solo si una persona la leyó completa y `publicada` cuando pasó una revisión independiente y el CI está en verde. No hace falta pasar por `revisada` para publicar. Si ninguna persona la revisó, se avisa: hoy lo dice el README. El sitio muestra las tres, con una etiqueta en las que no están publicadas.

El esquema completo está en `schemas/clase.schema.json`, en el repo de la app.

## 3. El formato: una clase en ciclos

Una clase de Paths To no es una lectura larga con preguntas al final. Es una serie de ciclos cortos de **leer poco, recuperar sin mirar y recibir una explicación**, que arranca recordando clases anteriores y termina con casos nuevos. Cada decisión de este formato sale de técnicas de estudio con buena evidencia:

| Técnica | Qué hace quien estudia | Dónde va en la clase |
|---|---|---|
| Recuperar de memoria | Contesta sin apuntes y después compara | Repaso inicial, chequeos entre bloques, autoevaluación final |
| Espaciar | Vuelve a un tema en días distintos, no todo seguido | Repaso inicial y preguntas de clases anteriores en la autoevaluación final |
| Preguntar antes de explicar | Predice o decide antes de leer la respuesta | Pregunta previa, la decisión antes de leer y la primera pregunta de cada chequeo |
| Ejemplos que se retiran | Ve un caso resuelto, después completa uno, después resuelve solo | Los bloques de lectura, en ese orden |
| Intercalar | Distingue casos parecidos sin que le digan cuál regla aplica | Autoevaluación final y error plantado |
| Explicar el porqué | Justifica una decisión con evidencia | Práctica y entrega |

> **Fuente:** Dunlosky y colegas (2013), [Improving Students' Learning With Effective Learning Techniques](https://acs.ist.psu.edu/ist521/dunloskyRMNW13.pdf), y Pashler y colegas (2007), [Organizing Instruction and Study to Improve Student Learning](https://ies.ed.gov/ncee/wwc/Docs/PracticeGuide/20072004.pdf), guía de práctica del IES. Recuperar y espaciar tienen la evidencia más fuerte; intercalar y retirar ejemplos dependen más del material. Ninguna de las dos promete que lo aprendido se use en un contexto muy distinto: por eso la autoevaluación final pide casos nuevos.

### La secuencia

| # | Paso | Tipo | Tiempo orientativo | Qué tiene que pasar |
|---|---|---|---|---|
| 1 | Pregunta previa | `pregunta_previa` | 5 a 10 min | Predecir o decidir algo del caso de la clase, antes de leer nada |
| 2 | Repaso | `autoevaluacion` (`id: repaso`) | 5 min | Dos o tres preguntas de **clases anteriores**: una de la clase anterior y, si existe, una de dos o tres clases atrás. No va en la primera clase del camino |
| 3 | Apertura | `recurso` (video) | 2 a 6 min | Un video corto que presenta el problema de la clase, no la respuesta. Recomendada. La bibliografía de la clase no es un paso: va en `clase.json` y el sitio la muestra al final, junto a los objetivos (ver "Videos y bibliografía") |
| 4 | Bloques de lectura | `lectura` + `autoevaluacion`, alternados, con algún `recurso` en el medio | 20 a 30 min en total, videos incluidos | Dos o tres bloques de 5 a 10 minutos. Cada uno termina con un chequeo de dos o tres preguntas. Un bloque puede tener un tramo de video que muestre lo que el texto no puede |
| 5 | Recursos | `recurso` | lo que dure el tramo | Opcional. El `para_que` pide una decisión o una comparación, no "mirá" |
| 6 | Práctica | `practica` | el grueso de la clase | A mano, con evidencia. Antes de correr el verificador, anotar qué se espera que diga |
| 7 | Error plantado | `error_plantado` | 15 a 20 min | Errores parecidos a aciertos, para contrastar |
| 8 | Autoevaluación final | `autoevaluacion` | 15 a 25 min | Casos nuevos, intercalados, y al menos una pregunta de una clase anterior |
| 9 | Entrega | `entrega` | 20 a 30 min | Una decisión revisada y la prueba que la cambió |

Si la clase tiene `decision` (sección 2), el sitio la muestra después de la pregunta previa y del repaso, antes de la apertura: no contamina lo que se escribe en la previa y no suma tiempo aparte, porque es una pregunta que ya está en un chequeo.

Los pasos 1, 4 y 9 siguen el orden que exige el validador (sección 8). El repaso, los chequeos y la autoevaluación final son pasos `autoevaluacion` comunes: el sitio ya muestra la explicación recién después de contestar y no deja avanzar sin responder, así que este formato no necesita cambios en la app.

### Videos y bibliografía

Una clase empieza con una cara y una voz que plantean el problema, y con una lista corta de dónde sale lo que se va a estudiar. Los videos entran donde muestran algo que el texto no puede, no para repetir el texto en otro formato.

**Apertura.**
- Va después de la pregunta previa (y del repaso, si hay), para no contaminar lo que la persona escribe antes de saber nada.
- Un video de 2 a 6 minutos, o un tramo de ese largo con `desde` y `hasta`. Presenta el problema o un caso real, no las respuestas de los chequeos.
- El `para_que` dice qué observar: «Anotá qué se rompe en cada caso», no «Mirá este video».
**Bibliografía de la clase.**
- Va en el campo `bibliografia` de `clase.json` (sección 2), no en la lectura. El sitio la muestra junto a los objetivos, en «Sobre esta clase», después de los pasos: así no se adelanta a la pregunta previa y queda a mano para volver a ella.
- Cada obra con su ficha en `recursos.json`, en dos grupos:
  - **Base**: lo que la clase usa o adapta. Son **todas** las fuentes que se atribuyen al final de cada sección, reunidas en un solo lugar, sin tope.
  - **Para profundizar**: una o dos lecturas o videos para después de la clase, con una línea de qué agregan.
  
  Autor, título, tipo, idioma y licencia salen de la ficha; en la clase solo se escribe el `para_que`. No repitas la bibliografía en Markdown.
- Entre dos obras parecidas, se prefiere la que tiene **edición en los dos idiomas**. Si una obra base existe solo en un idioma, el `para_que` lo dice.

**Videos dentro de un bloque.**
- Solo cuando mostrar es mejor que contar: un procedimiento, una herramienta en uso, un proceso que cambia con el tiempo. No se usa un video para decir lo mismo que el texto.
- Va como paso `recurso` entre el bloque de lectura y su chequeo, o entre dos bloques. Un tramo de hasta 6 minutos, marcado con `desde` y `hasta`.
- El chequeo que sigue pregunta también por lo que mostró el video: si nada del video entra en el chequeo, sobra.
- El tiempo del video cuenta en los minutos del bloque: se recorta texto para que entre, no se suma.

**Cómo elegirlos.**
- Material existente, nunca hecho para la clase con datos inventados. La sección 4 dice qué se puede copiar y qué solo enlazar; un video de YouTube sin licencia abierta se enlaza o se incrusta con el reproductor oficial (sección 6), pero no se descarga ni se vuelve a subir.
- **Idioma y subtítulos.** Se prefiere el original en inglés con **subtítulos en español y en inglés**, comprobados: una persona abre los subtítulos de los dos idiomas y confirma que existen, que se sincronizan y que dicen lo que se oye (no basta con que la plataforma ofrezca traducción automática). Si el video es en castellano, tiene que tener subtítulos en inglés comprobados o una alternativa en inglés: otro video que muestre lo mismo o un texto que resuma el tramo. La ficha del video en `recursos.json` dice `idioma` (el del audio) y `subtitulos` con los comprobados, por ejemplo `"subtitulos": ["en", "es"]`; el sitio lo muestra en el idioma de la página.
- Un video sin subtítulos no va, aunque sea bueno: se busca otro o se deja la idea en el texto.
- Sin música de fondo ni adornos que distraigan, una persona que explica o una pantalla que muestra el procedimiento, y que el tramo elegido se entienda sin ver el resto.
- Una persona lo mira completo antes de proponerlo y pone la fecha en `revisado`.

> **Fuente:** Brame (2016), [Effective Educational Videos: Principles and Guidelines for Maximizing Student Learning from Video Content](https://doi.org/10.1187/cbe.16-03-0125), *CBE—Life Sciences Education*, que resume los principios de aprendizaje multimedia de Richard Mayer (segmentar, señalar, quitar lo que sobra, no repetir en texto lo que se narra) y los aplica al video; Guo, Kim y Rubin (2014), [How video production affects student engagement](https://doi.org/10.1145/2556325.2566239), que en cursos de edX encontraron que el tiempo de visualización cae en videos de más de 6 minutos; y Noetel y colegas (2021), [Video Improves Learning in Higher Education: A Systematic Review](https://doi.org/10.3102/0034654321990713), donde el video sumado a la enseñanza existente mejoró el aprendizaje más que usado en su lugar. Para la bibliografía no hay evidencia de que mejore el aprendizaje por sí sola: está para que se sepa de dónde sale cada idea y se pueda seguir estudiando.

### Los bloques de lectura

- Cada bloque enseña **una sola decisión** y termina con su chequeo. Si un bloque necesita dos chequeos, son dos bloques.
- Los bloques van de más ayuda a menos: el primero muestra un caso **resuelto** y explica cada paso; el segundo da un caso parecido con **una razón para completar**; el último pide **decidir sin ayuda**.
- Dentro de un bloque no se escribe la respuesta justo debajo de la pregunta: el sitio no la oculta. Las preguntas que tienen respuesta van al chequeo, donde la explicación aparece después de contestar.
- El "Para llevarte" va al final del último bloque.
- Para no romper el progreso de quien ya hizo la clase, el primer bloque conserva el `id` que tenía la lectura (`lectura`); los siguientes llevan `id` nuevos (`lectura-2`, `lectura-3`).

### Los chequeos

- Dos o tres preguntas, de memoria y sin volver a la lectura. Al menos una es de **decidir en un caso**, no de repetir una definición.
- La primera pregunta del chequeo puede adelantarse a lo que el bloque siguiente explica: equivocarse ahí está bien, la explicación lo dice.
- La explicación dice cuál es el error más probable y qué había que mirar para no cometerlo.
- No reutilices en la autoevaluación final una pregunta de un chequeo: si se acierta por haberla visto hace diez minutos, no mide nada.
- La pregunta de la `decision` sale de un chequeo. Elegí una que:
  - se entienda y se pueda pensar sin haber leído: no cita la lectura, la apertura ni un caso del bloque («en el primer párrafo», «en la llamada de…»);
  - toque la idea central del bloque, no un dato de vocabulario;
  - tenga opciones que sean errores razonables, no trampas, y que no se adivinen por la forma.
  Intentar responder antes de leer ayuda a recordar justamente lo que se preguntó, aunque se falle: Richland, Kornell y Kao (2009), «The pretesting effect», y la revisión de Pan y Carpenter (2023) en Educational Psychology Review. Si ninguna pregunta de la clase cumple esto, poné `"decision": false`; la pregunta previa ya cumple la función de pensar antes de leer.

### El repaso y el espaciado entre clases

- El repaso pregunta lo de clases anteriores que se va a usar en esta. Si no hay nada que usar, pregunta lo más importante de la clase anterior.
- Al escribir una clase, escribí también **dos preguntas de repaso para las clases que vienen**, con su explicación, en la descripción del pull request bajo el título "Para el repaso". Quien escriba la clase siguiente las toma de ahí.
- Las preguntas de repaso no son copias de la autoevaluación: el mismo criterio, otro caso.
- **Cada error lleva a otra práctica, días después.** La descripción del pull request dice en qué clase vuelve cada criterio (no la explicación que lee quien estudia), y el repaso de esa clase lo trae con un caso distinto. Así, quien se equivocó o contestó «No sé» lo vuelve a intentar en vez de solo releer la explicación, que no es lo mismo que poder recuperarlo y usarlo. Fuentes: Roediger y Karpicke (2006), [Test-enhanced learning](https://pubmed.ncbi.nlm.nih.gov/16507066/); Yang y colegas (2021), [Testing (quizzing) boosts classroom learning](https://doi.org/10.1037/bul0000309).
- **Casos que mezclan temas y obligan a elegir criterio.** Desde la tercera clase de un tramo, el repaso o la autoevaluación final traen al menos un caso que junta temas de clases anteriores. Lo difícil ahí es decidir qué criterio aplica: por ejemplo, autorización, evidencia de un acceso y prioridad del riesgo en un mismo caso, con la decisión justificada antes de ver la explicación. Se intercala para distinguir problemas parecidos, no para alternar temas por alternar. Fuente: Brunmair y Richter (2019), [Similarity matters](https://pubmed.ncbi.nlm.nih.gov/31556629/).

## 4. De dónde sale el material

**El material se arma buscando y compaginando lo que ya existe y se puede usar. No se inventan datos.** Escribir de cero es para lo que une las partes: la explicación propia, las preguntas y las consignas.

| Licencia del original | Qué se puede hacer |
|---|---|
| Dominio público, CC BY, o CC BY-SA compatible con la de este repo (2.0 en adelante) | Copiarlo, traducirlo o adaptarlo dentro de la clase, con atribución |
| CC con NC (no comercial) o ND (sin derivadas), o sin licencia abierta | Solo enlazarlo, con una línea propia que diga qué mirar y para qué |

- **La atribución va por sección**, al final de cada parte que usa material de otros, y dice cuatro cosas: autor, enlace, licencia y qué se cambió. Por ejemplo:

  ```md
  > **Fuente:** adaptado de [Título del original](https://...), de Autor, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: traducción, recorte y ejemplos propios.
  ```

- **Sin fuente, no va.** Todo dato verificable (una fecha, una cifra, un incidente, una definición formal, un artículo de una ley) lleva su fuente. Si no la encontrás, sacá el dato.
- **Los casos ficticios se marcan como ficticios**, en el mismo lugar donde aparecen. Nadie tiene que preguntarse si ese comercio o ese ataque existieron.
- Si no encontrás la licencia, tratalo como sin licencia abierta.

### En dos idiomas

**Toda clase y todo desafío se publican en español y en inglés.** El español es el idioma de partida: se escribe y se revisa primero en español, y la versión en inglés se traduce de esa.

**Cómo se guarda.** Cada traducción vive al lado de su original, en la misma carpeta, con el código del idioma antes de la extensión. La estructura (ids, orden de los pasos, respuestas correctas) está solo en el español; la traducción tiene solo texto.

- **Markdown:** el archivo entero traducido, con la huella del original en el frontmatter. `lectura.md` → `lectura.en.md`, `consigna.md` → `consigna.en.md`, y así con cada `.md` que muestra el sitio (lecturas, práctica, error plantado, entrega, consigna y rúbrica de un desafío).

  ```markdown
  ---
  original: d23f951a1d3b
  ---
  # Counting lines (7 min)
  ```

- **JSON:** un archivo hermano con `original` y solo los textos. `clase.json` → `clase.en.json`, `chequeo-1.json` → `chequeo-1.en.json`; también `tramo.json`, `recursos.json`, `camino.json` y `desafio.json`. Las listas con id (pasos, preguntas, bibliografía, recursos) se escriben como un objeto por id, así reordenar un paso no corre los textos:

  ```json
  {
    "original": "c0dc64976718",
    "titulo": "Risk: likelihood, impact and what to do about each risk",
    "pasos": { "previa": { "titulo": "One test before opening", "texto": "..." } }
  }
  ```

  Se traducen `titulo`, `objetivos`, `bibliografia.<ref>.para_que` y, de cada paso, `titulo`, `texto`, `pista` y `para_que`; de cada pregunta, `enunciado`, `opciones`, `explicacion` y `respuesta_modelo`; de cada ficha de recursos, `titulo` y `por_que`. Las `opciones` y los `objetivos` van por posición y con el mismo largo que en el español. La referencia completa, archivo por archivo, está en `docs/idiomas.md` del repo `pathsto/app`.

- **La huella.** `original` son los primeros 12 caracteres del SHA-256 del original en el momento de traducir (en un JSON, calculada solo sobre sus textos: cambiar `version`, `estado` o los minutos no la deja vieja). No se calcula a mano: desde `app`, `npm run traducir` lista qué falta o quedó viejo y con qué huella, y `npm run traducir -- --plantilla <archivo>` imprime un archivo para empezar.

**Cómo avisa el sitio.** Si el original cambia, la huella deja de coincidir: el validador avisa sin fallar, y el sitio muestra la traducción con un aviso de que puede estar desactualizada. Lo que falta traducir se ve en español, con un aviso. El validador da error solo si una traducción no se puede leer o no tiene `original`. Cada clase dice en qué idiomas está.

**Cómo se traduce.**
- **Fiel al original.** Se traduce lo que dice la versión en español: no se agregan datos, ejemplos ni explicaciones, y no se saca nada. Si al traducir aparece un error o algo poco claro, se corrige primero en español y después se traduce.
- **Las mismas fuentes.** Las atribuciones, los enlaces y las citas son los mismos. Si una fuente tiene edición oficial en el otro idioma, la versión traducida puede enlazar esa edición, siempre que diga lo mismo; si no, enlaza la original.
- **Los casos ficticios siguen marcados como ficticios**, y los nombres de personas y comercios ficticios no se cambian.
- **Términos técnicos.** Se usa el término del oficio en cada idioma. La primera vez que aparece un término en la versión en español va con su equivalente en inglés entre paréntesis, por ejemplo integridad (*integrity*), y en la versión en inglés no hace falta el español.
- **Lo que tiene que funcionar igual:** las preguntas tienen las mismas opciones, en el mismo orden y con la misma correcta; los comandos, nombres de archivo y salidas de un laboratorio no se traducen.
- **Las fuentes adaptadas mantienen su licencia.** Traducir es adaptar: solo se traduce lo que la tabla de arriba permite adaptar. Lo que solo se enlaza sigue solo enlazado, en los dos idiomas.

**Cómo se verifica.** Antes de publicarla, una revisión independiente, hecha por alguien o por un agente que no la tradujo, compara la traducción con el español, párrafo por párrafo: que no falte ni sobre nada, que los términos sean los del oficio y que los datos, cifras y respuestas correctas coincidan. Se publica con esa revisión y el CI en verde, y se avisa que ninguna persona la revisó. Una traducción entra con el mismo `estado` que tenía el español. `revisada` se usa solo si una persona leyó la clase completa.

**Cuando cambia el español,** la traducción se actualiza en el mismo pull request o queda marcada como desactualizada hasta que alguien la ponga al día.

**El sitio no traduce al vuelo.** Cada versión es un archivo de este repo, con su revisión independiente. Si una clase todavía no está en un idioma, el sitio muestra la versión en español o en inglés, nunca una traducción generada al vuelo.

### Aportá un idioma

El español y el inglés son obligatorios. **Cualquier otro idioma es bienvenido**: si querés que el camino se pueda estudiar en portugués, chino, francés o el idioma que hables, podés traducirlo vos, de a una clase por vez.

1. **Elegí qué traducir.** Empezá por una clase o un desafío que ya esté en `publicada` en español. Una clase entera en un pull request, aunque sea una sola, sirve más que medio camino a medio hacer. Si querés avisar que estás con un idioma, abrí un issue con el título «Traducción al <idioma>», así nadie repite el trabajo.
2. **Creá los archivos.** Cada archivo traducido va al lado del original, con el mismo nombre y el código del idioma antes de la extensión: `lectura.pt.md`, `chequeo-1.pt.json`. El código es el de dos letras de la norma ISO 639-1 (`pt`, `zh`, `fr`).
   Los JSON llevan solo los textos, como se explica en «Cómo se guarda». Si el idioma es nuevo, sumalo al final de `"idiomas"` en `camino.json` (por ejemplo `["es", "en", "pt"]`): el sitio arma `/pt/` solo. La interfaz del sitio (botones, menús) se traduce aparte, en `site/src/textos/<idioma>.json` del repo `pathsto/app`; mientras falte, se ve en español.
3. **Marcá de qué versión sale.** Cada archivo traducido lleva `original` con la huella del archivo en español del que partiste: en el frontmatter si es Markdown, como primer campo si es JSON. `npm run traducir -- --idioma <código>` te la da y te arma la plantilla. Con eso el sitio avisa cuando el original cambió y la traducción quedó vieja.
4. **Traducí desde el español**, con las reglas de arriba: fiel, sin agregar datos, con las mismas fuentes y los términos del oficio de tu idioma. Si encontrás un error en el original, abrí un issue o un pull request aparte para el español: así lo corregimos para todos.
5. **Hacé revisar la comparación.** Alguien que lea los dos idiomas, o un agente en una conversación nueva, compara párrafo por párrafo y anota qué falta, qué sobra y qué dato no coincide. Comprobá vos cada observación. No hace falta esperar a una persona.
6. **Abrí el pull request** con el título «Traducción al <idioma>: <clase>». Contá de qué versión partiste, cómo se revisó, si alguna persona la leyó completa y qué términos te costó traducir y cómo los resolviste. El validador tiene que pasar igual que con una clase nueva (sección 8).

Una traducción a un idioma nuevo no bloquea nada: se publica con esa revisión y el CI en verde, y si el original cambia después, queda marcada como desactualizada hasta que alguien la ponga al día. Gracias por sumarte.

## 5. Reglas de contenido

**Objetivos.** De uno a cinco, con un verbo que se pueda observar: identificar, clasificar, comprobar, explicar, diseñar. Nada de "entender" o "conocer".

**Lectura.**
- Corta: que se lea en 20 a 30 minutos sumando todos los bloques. Si no entra, son dos clases.
- En bloques de 5 a 10 minutos, cada uno con su chequeo (sección 3).
- En castellano claro, de vos a vos. Términos en inglés solo cuando son los que se usan en el oficio, y explicados la primera vez.
- La versión en inglés, en inglés claro y directo (*you*), con las mismas frases cortas.
- Ejemplos cotidianos y cercanos: un comercio de barrio, un consultorio, tu celular.
- Cerrá con "Para llevarte" (tres o cuatro ideas).

**Qué ayuda vale en cada paso.**
- La consigna de cada práctica empieza con una línea **"Ayuda permitida:"** que dice cuál de estos niveles vale:
  - **Sin ayuda**: solo lo que la clase te dio.
  - **Documentación**: manuales, la ayuda de un comando, la referencia de una herramienta. Sirve para buscar cómo se usa algo, no para que te den la respuesta.
  - **Asistente permitido**: quien estudia puede usar su propio asistente de IA. El asistente propone; la persona decide, comprueba y anota qué aceptó y qué descartó. Si la práctica lo usa, hay una alternativa gratuita.
- La pregunta previa, los chequeos, la autoevaluación y la primera vez que se hace algo son siempre **sin ayuda**.
- Toda práctica se puede hacer completa **sin pagar nada ni crear cuentas**. Un asistente nunca es requisito.

**El sitio no usa IA; quien estudia, puede.**
- **El sitio y el servidor que corrige no usan IA** ni servicios pagos: ni modelos, ni agentes, ni APIs con clave. Nada en el sitio genera, traduce, corrige ni responde con un modelo.
- **Quien estudia puede usar su propio asistente**, el que tenga, según el nivel de "Ayuda permitida" de cada actividad. Hoy mucha gente estudia con IA y está bien, siempre que lo que se pide sin ayuda se haga sin ayuda.
- **Ninguna práctica puede exigir un servicio pago** ni una cuenta. Si una actividad usa un asistente, la clase da una alternativa gratuita para quien no tenga.
- **Tramos que estudian modelos y agentes** (`modelos-ia`, `agentes`, `seguridad-modelos`, `seguridad-agentes`, `agentes-en-operaciones`): se puede trabajar con el asistente que cada uno tenga. Siempre hay una alternativa gratuita que permite hacer la misma práctica: un **modelo abierto que corre localmente** (la clase dice cuál, de dónde se descarga, con qué licencia y cuánta memoria pide) o **salidas ya guardadas** de un agente, con su fecha y su contexto, para quien no pueda correr un modelo. Lo que se evalúa no puede depender de qué asistente tenga cada uno.

- Una regla de "sin ayuda" en casa ordena la práctica; no prueba que se cumplió. Lo que demuestra que alguien sabe hacerlo solo es la variante sin ayuda del cierre (abajo) y la evaluación del tramo, que la persona se toma sin ayuda ([DESAFIOS.md](DESAFIOS.md), sección 10). Nunca se usa un detector de texto generado para acusar a nadie.

**Práctica.**
- La primera vez que se hace algo, se hace **a mano**: de memoria, sin ayuda y con sus propias palabras. La consigna lo dice con su línea "Ayuda permitida", no con una etiqueta "sin IA" en cada paso. El agente aparece en clases posteriores, cuando la persona ya sabe hacerlo y puede detectar sus errores.
- **Si una práctica permite asistente**, la clase cierra con una **variante sin ayuda**: un caso nuevo y corto, en la autoevaluación final, donde hay que predecir el resultado, justificarlo y decir qué evidencia lo contradiría. La variante cambia la relación entre las piezas (otro rol, otra dependencia), no solo los nombres.
- **En programación, la ayuda se retira de a un paso.** Primero un ejemplo resuelto y explicado, después uno a medio hacer para completar y después uno nuevo sin pasos. Siempre queda un camino para volver a la explicación. Fuentes: Atkinson, Renkl y Merrill (2003), [Transitioning from studying examples to solving problems](https://doi.org/10.1037/0022-0663.95.4.774); Barbieri y colegas (2023), [A meta-analysis of the worked examples effect on mathematics performance](https://doi.org/10.1007/s10648-023-09745-1). El efecto baja cuando la persona ya tiene experiencia.
- **Las prácticas largas van en tramos.** Una práctica de más de una hora se parte en tramos con un propósito cada uno y un punto para retomar: qué dejar guardado y por dónde seguir. Cada tramo declara sus minutos en el encabezado, con «(N min)», que es lo que el sitio suma. No se agregan tramos de relleno. Fuente: Sweller, van Merriënboer y Paas (2019), [Cognitive architecture and instructional design: 20 years later](https://doi.org/10.1007/s10648-019-09465-5).
- Tiene que producir **evidencia**: un comando y su salida, un archivo, un diagrama. La práctica pide anotar cómo se comprobó cada resultado.
- Antes de comprobar algo (correr el verificador, abrir la solución, mirar una salida), la consigna pide **anotar qué se espera ver**. Después, comparar y explicar la diferencia.
- Cada hallazgo se escribe con lo que la evidencia **no** demuestra.
- Si tiene laboratorio, corre **en la computadora de quien estudia**, sin exponer nada a internet (`--network none` cuando se puede), con un `README.md` que explique cómo levantarlo, un verificador (`check.sh`) que diga si se resolvió y un `probar.sh` que lo resuelva de punta a punta para quien mantiene la clase.
- Si el laboratorio tiene respuestas, que no se puedan leer a simple vista (por ejemplo, guardadas como hashes) y que cambien en cada corrida.
- **Nunca** se practica contra sistemas de terceros sin autorización escrita. Las plataformas externas (picoCTF, PortSwigger, TryHackMe...) solo se enlazan; no se copian sus retos.

**Error plantado.**
- Al menos un error que no sea obvio, escrito con el mismo tono seguro que el resto. Un buen error plantado se parece a lo que escribiría un asistente de IA: ordenado, convincente y equivocado.
- El enunciado dice cuántos errores hay.
- La solución explica por qué está mal y qué hacía falta para darse cuenta.
- Poné al lado de cada error algo correcto que se le parezca, para que haya que distinguirlos y no solo detectar lo raro.
- **Que no se resuelva por la forma.** Si las afirmaciones parecidas van de a pares (salen del mismo dato o repiten la misma frase), no pongas exactamente un error en cada par: quien lo nota encuentra los errores sin razonar. Dejá al menos un par con las dos correctas (o las dos equivocadas) y al menos un error en una afirmación sin pareja. Antes de entregarlo, probá la estrategia del atajo: si elegir «uno de cada par», «la más larga» o «la que repite la frase de la consigna» encuentra todos los errores, cambialo.
- Para cada error, la consigna pide la **evidencia que lo refuta** y, si hay laboratorio, **la prueba mínima** que lo muestra. La solución explica también por qué la alternativa correcta no tiene el mismo defecto.
- Si el error sale de una respuesta real de un asistente, se guarda ya escrito en `error.md`, con la fecha en que se obtuvo. La clase no depende de que un asistente vuelva a equivocarse igual.

**Autoevaluación.**
- Al menos tres preguntas. Mezclá opción múltiple con alguna abierta.
- Cada pregunta tiene su explicación, que se muestra después de contestar. La explicación enseña: no dice solo "es la B".
- Las opciones incorrectas son errores que alguien comete de verdad, no relleno.
- La autoevaluación final usa **casos que no aparecieron** en la clase y mezcla los temas sin anunciar cuál toca.
- Incluye al menos una pregunta de una clase anterior, salvo en la primera clase del camino.

**Entrega.**
- La plantilla siempre incluye la comparación con la pregunta previa y un **informe de verificación**: qué hizo la persona sola, qué consultó, si usó IA para qué y cómo comprobó cada resultado.
- Si usó un asistente, el informe registra solo tres cosas: **qué le pidió, qué sugerencia descartó y por qué, y cómo comprobó lo que aceptó**. No se piden conversaciones completas, ni datos de terceros, ni capturas de cuentas. El informe sirve para pensar el propio proceso; no prueba quién hizo qué.
- En la comparación con la pregunta previa pide **una decisión que haya cambiado y la prueba que la cambió**, no solo "qué aprendí".

## 6. Recursos externos

Lo que se enlaza como paso de una clase, y cada obra de la bibliografía, tiene su ficha en `recursos.json`. Un video de YouTube se puede mostrar con el reproductor oficial, en modo privacidad mejorada, si su ficha dice `"embebible": true` y quien lo subió permite insertarlo; marcá en el paso desde qué minuto (`desde`) y hasta cuál (`hasta`). El sitio arranca el video en `desde` y lo corta en `hasta`.

No pegues reproductores (`<iframe>`) ni HTML dentro de los archivos Markdown: un video va siempre como paso `recurso`, así lleva su ficha, su licencia y el modo privacidad. El validador avisa si un Markdown trae un `<iframe>`.

Cada ficha dice quién lo hizo (`autor`), la `licencia`, el `idioma`, la fecha en que una persona abrió el enlace y confirmó que sirve (`revisado`, o `null` si falta) y **por qué vale la pena** (`por_que`). Un video dice además qué subtítulos comprobados tiene (`subtitulos`, por ejemplo `["en", "es"]`). El enlace tiene que ser `https`.

## 7. Antes de proponer la clase

- Leé y revisá **todo** antes de proponerlo, y verificá cada dato contra su fuente.
- La revisión independiente tiene que poder resolver la práctica **sin ver la solución**. Si no puede, la clase vuelve a escribirse.

## 8. Cómo proponer la clase

1. Hacé un fork de este repo y una rama.
2. Armá la clase con la estructura de la sección 1 y el formato de la sección 3 y ponele `carpeta` en `tramo.json`.
3. Desde la carpeta que contiene `ciberseguridad`, cloná la app y la base de tramos comunes y corré el validador:
   ```sh
   git clone https://github.com/pathsto/base
   git clone https://github.com/pathsto/app
   cd app && npm install
   npm run validar -- ../ciberseguridad
   ```

   Tiene que terminar en `Contenido válido`. Los avisos no lo frenan: marcan lo que falta revisar. Si la clase tiene laboratorio, corré también su `probar.sh`.
4. Mirala en el sitio, desde `app`, con `npm run dev -w site` (queda en `http://localhost:4321`). Sin la API el progreso se guarda solo en el navegador, y alcanza para recorrerla.
5. Abrí el pull request con:
   - qué clase es y de qué tramo,
   - de dónde sale el material y cómo verificaste cada dato contra su fuente,
   - la salida del validador.

### Qué controla el validador

Si algo de esto no se cumple, el validador falla y el sitio no se arma:

- Cada carpeta de `tramos/` se llama como el `id` de un tramo de `camino.json` y tiene su `tramo.json`.
- Están todos los pasos obligatorios, la pregunta previa va primera, la lectura antes de la práctica y la entrega última y una sola.
- La pregunta previa y la autoevaluación tienen `sin_ia: true`.
- Cada paso tiene `id` y no se repite; cada tipo de paso tiene sus campos obligatorios y ninguno de más.
- El `id` de la clase es el de su tramo y su número, la `carpeta` empieza con ese número y no hay carpetas en `clases/` sin nombrar en `tramo.json`.
- Los nombres van en minúsculas, sin acentos ni espacios, y todos los archivos que nombra la clase existen.
- Hay de uno a cinco objetivos, la `version` es del tipo `1.0.0` y el `estado` es uno de los tres.
- Una práctica con `solucion` tiene `entrega: true`.
- Si hay `lab`, la carpeta existe, tiene `README.md` y `probar.sh`, y el script de `verifica` existe y está adentro.
- La autoevaluación tiene al menos tres preguntas, sin repetir `id`, todas con explicación. Las de opción marcan como correcta una que existe y las abiertas traen `respuesta_modelo`.
- Cada recurso citado tiene su ficha, con todos los datos de la sección 6, y solo se embeben videos de YouTube.
- Cada obra de la `bibliografia` cita una ficha que existe, con `grupo` `base` o `profundizar` y su `para_que`, y ninguna ficha se cita dos veces.
- La `decision`, si la hay, apunta a una pregunta de opción de un chequeo que viene después de una lectura.

### Qué mira la revisión independiente

La hace alguien, o un agente, que no escribió la clase. Se publica con esta lista cumplida y el CI en verde. Si ninguna persona leyó la clase completa, se avisa y no se usa `revisada`.

- [ ] El validador pasa.
- [ ] La pregunta previa hace pensar y no se contesta con la lectura.
- [ ] Está en español y en inglés, la traducción es fiel (sin datos ni fuentes de más o de menos) y la comparó párrafo por párrafo quien no la tradujo.
- [ ] Cada video tiene subtítulos comprobados en español y en inglés, o, si es en castellano, subtítulos en inglés o una alternativa en inglés.
- [ ] La lectura va en bloques cortos, cada uno con su chequeo, y la ayuda disminuye de un bloque al siguiente.
- [ ] Hay repaso de clases anteriores al principio y al menos una pregunta de una clase anterior en la autoevaluación final (salvo en la primera clase).
- [ ] La autoevaluación final tiene casos nuevos y no repite preguntas de los chequeos.
- [ ] La clase declara su `decision`, una pregunta que se piensa sin haber leído y toca la idea central, o `false` si ninguna sirve.
- [ ] La práctica pide anotar qué se espera antes de comprobar.
- [ ] Cada práctica dice qué ayuda está permitida, y se puede hacer completa sin pagar ni crear cuentas.
- [ ] Si una práctica permite asistente, la autoevaluación final trae una variante sin ayuda que cambia la relación entre las piezas.
- [ ] El error plantado pide la evidencia que refuta cada error.
- [ ] Hay apertura con un video corto que plantea el problema y bibliografía de la clase (base y para profundizar), cada obra con su ficha.
- [ ] Cada video dura hasta 6 minutos o se marca el tramo, dice qué observar, muestra algo que el texto no puede y el chequeo siguiente pregunta por él.
- [ ] Los tiempos suman los `minutos` de la clase: si se agregó algo, se dice qué se recortó.
- [ ] Cada dato verificable tiene fuente y los casos ficticios están marcados.
- [ ] Lo adaptado tiene una licencia que lo permite y su atribución por sección: autor, enlace, licencia y cambios.
- [ ] La práctica se puede hacer a mano y produce evidencia.
- [ ] El laboratorio, si hay, corre local y su `probar.sh` pasa.
- [ ] El error plantado no es obvio y su solución enseña.
- [ ] El error plantado no se resuelve por la forma: ningún atajo (uno por par, la más larga) encuentra todos los errores.
- [ ] Las explicaciones de la autoevaluación enseñan algo.
- [ ] La plantilla de entrega trae la comparación con la pregunta previa y el informe de verificación.
- [ ] Lo que tiene NC, ND o no tiene licencia abierta está solo enlazado.
- [ ] Nada pide atacar sistemas de terceros.
- [ ] Nada exige un servicio pago ni una cuenta. Si se usa un asistente, hay alternativa gratuita (modelo abierto local o salidas guardadas).

### Antes de abrir el PR

Las fallas que más se repitieron en las revisiones. Repasalas antes de proponer:

- [ ] Cada explicación trae la respuesta de referencia, no solo una pista. No termina con notas internas como «Repaso previsto: clase N» o «En la clase N…».
- [ ] La práctica tiene al menos un caso nuevo sin preguntas guía, donde el criterio que decide no es el que sugiere la superficie.
- [ ] El repaso obliga a elegir método sin nombrar las opciones.
- [ ] La autoevaluación final prueba la decisión nueva de la clase, no solo las anteriores.
- [ ] Ni las opciones ni el error plantado se adivinan por la forma: el largo, la única opción que usa el dato del enunciado, la medida que siempre dice la persona técnica (o siempre la lega), los verbos («alcanza», «demuestra») o los pares con un solo error.
- [ ] Si hay una demostración o una simulación, quien estudia ve la consecuencia de su decisión, sin riesgo para nadie.
- [ ] Los créditos de subtítulos se consultaron en la fuente (en TED, su API por obra e idioma). No se dan por faltantes sin comprobarlo.
- [ ] No se usa jerga que todavía no se vio.
- [ ] La descripción del pull request dice qué es la clase y cómo se verificó, no cómo fue el proceso de revisión.

## 9. Versiones

Cada clase tiene su `version` (`1.0.0`). Si cambiás algo menor, como una errata o un enlace, subí el último número. Si cambia lo que se pide hacer, subí el del medio. Si la clase es otra, el primero. El progreso de cada persona guarda con qué versión hizo la clase.

## Licencia

Al proponer contenido aceptás publicarlo con la licencia de este repo, [CC BY-SA 4.0](LICENSE).
