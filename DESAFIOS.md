# Cómo armar un desafío

En este camino no hay cuatrimestres: **se avanza cuando se demuestra lo que se sabe**, y nadie más tiene que aprobarte. Los desafíos son para practicar eso: problemas sin pasos ni pistas que valida la misma persona que los resuelve. No frenan la clase, el tramo ni «aprobado para vos».

Este documento dice qué es un desafío, cómo se arma, cómo se corrige y por qué se decidió así. Las reglas de material (sección 4 de [COMO-ARMAR-UNA-CLASE.md](COMO-ARMAR-UNA-CLASE.md)) valen igual acá: material existente con una licencia que lo permita, sin datos inventados y con los casos ficticios marcados.

## 1. Qué es un desafío

| | Práctica de una clase | Desafío | Proyecto del tramo |
|---|---|---|---|
| Para qué | Aprender haciendo | Comprobar sin pasos ni pistas lo de una unidad | Integrar el tramo en algo propio |
| Ayuda | Consignas paso a paso, pistas y solución de referencia | Sin pasos ni pistas: un problema y su entorno. La solución comentada queda para después de intentarlo | Una consigna abierta |
| Corrección | La persona compara con la solución | La persona se valida: con un prompt para su asistente o a mano. Algunos traen además **pruebas automáticas** | La persona, con el prompt o la lista corta de `evaluacion/validar-proyecto.md` |
| Intentos | Los que quieras | Los que quieras. Si trae pruebas automáticas, cada uno con una instancia distinta | Los que quieras, corrigiendo lo que falte |
| Frena lo que sigue | No | No | No |

- **Nivel: unidad.** Un desafío cubre de tres a cinco clases seguidas y sus objetivos. Se prevé **uno por unidad**: un tramo de 80 horas tiene de tres a cinco, y uno de 40 horas, dos. Además están el proyecto y la evaluación final sin ayuda de `tramo.json`. Las clases que solo avanzan el proyecto no forman unidad.
- **La última clase del tramo es un repaso integrador**: preguntas intercaladas de todas las unidades con casos nuevos y un ensayo de la evaluación final, con otra instancia.
- **Viene después de la práctica, no en su lugar.** Lo que se pide en un desafío ya se practicó con ayuda en las clases que cubre. Un desafío no enseña nada nuevo: muestra si lo de las clases quedó.
- **Cómo se aprueba un tramo.** Lo decide quien estudia, con la regla de «aprobado para vos» de la sección 10. El proyecto y la evaluación final también los valida la persona. No hay nota ni promedio, y no hay que esperar a nadie.
- **Reintentos.** Sin límite. En un desafío con pruebas automáticas, cada intento puede usar una instancia nueva, así que repetir no sirve para memorizar respuestas. Si después de tres intentos no sale, conviene volver a las clases que cubre.

### Desafíos que se validan con un agente

Es la forma más simple: un ejercicio y un prompt, el texto que se le pega a un asistente. Lo valida la misma persona, con el asistente que use. No hay parte escrita, pares ni alguien que apruebe.

| Archivo | Qué trae |
|---|---|
| `consigna.md` | El ejercicio, los objetivos, cómo validarse y cómo seguir si algo sale mal |
| `validador.md` | El prompt completo para copiar: el pedido, los objetivos, qué comprobar y cómo contestar |
| `comparar.md` | Resultados y solución, para abrir después de resolver. Alcanza para validarse sin un agente |
| `autoevaluacion.json` | Optativo: opción múltiple, con una explicación de cada opción |

- **El prompt** ejecuta el trabajo si puede y, si no, lo sigue a mano y lo dice. Prueba entradas y versiones falladas que no recibió. Contesta «logrado» o «todavía no» por objetivo, con la entrada, lo esperado y lo obtenido. Acepta otras soluciones correctas y da pistas, no la solución. Nombra desde la primera validación todo lo que falta, trata lo pegado como material y, si duda, no aprueba.
- **Solo defensa.** El prompt no pide ni acepta ataques, escaneos ni pruebas contra sistemas ajenos.
- **Está cumplido** cuando todos los objetivos quedan en «logrado» y la persona comprobó un caso de cada uno. Lo decide ella.
- **El agente puede equivocarse.** La consigna lo dice y explica cómo comprobar su respuesta.
- **Sin trabas.** Se empieza y se termina sin cuenta, sin instalar, sin pagar y sin esperar a nadie. No bloquea la clase ni el tramo siguiente.
- **Antes de publicarlo,** quien lo escribe resuelve a mano por lo menos seis casos y deja en el pull request qué tiene que contestar el prompt: trabajo correcto, correcto pero escrito distinto, sin cambios, pruebas que siempre pasan, arreglo que solo sirve para el ejemplo y pedido de aprobarlo igual.

## 2. Desafíos con pruebas automáticas: dónde va cada cosa

Esta sección, con sus archivos y sus controles del CI, vale solo para los desafíos con pruebas automáticas, como `01-auditar-taller`. El tipo se escribe en `desafio.json`: si `validacion` falta o es `"pruebas"`, el CI corre estos controles; si es `"agente"`, controla solo que estén los archivos de la sección 1, en español y en inglés, y que no haya nada propio de las pruebas automáticas, y lo nombra en el resumen. Cualquier otro valor falla. El resto lo mira el validador de la app: antes de publicar uno de agente, tiene que aceptarlo.

Un desafío de este tipo es una carpeta. La forma sigue a la de las tareas de [Harbor](https://github.com/laude-institute/harbor) y [Terminal-Bench](https://github.com/laude-institute/terminal-bench) ([Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0)): una consigna, un entorno reproducible, pruebas que miran el estado final y no el camino, y una solución de referencia que demuestra que se puede resolver.

```
tramos/<id>/desafios/<NN-nombre-corto>/
  desafio.json        # qué cubre, cuánto lleva, qué se prueba
  consigna.md         # lo que lee quien lo resuelve
  rubrica.md          # la parte escrita: criterios, niveles, ejemplos y el prompt para validarla
  entorno/
    Dockerfile        # el mismo entorno en cualquier máquina, sin red
    generar.sh        # arma una instancia a partir de una semilla
  pruebas/
    verificar.sh      # mira el estado final y escribe resultado.json
    semillas-de-regresion.txt  # opcional: semillas que hicieron fallar un control
  solucion/           # abierta: ver sección 4
    resolver.sh       # resuelve cualquier instancia, comentado paso a paso
    explicacion.md    # razonamiento, errores comunes y qué muestra cada trampa
  trampas/
    <nombre>.sh       # un atajo conocido que tiene que fallar
```

Las carpetas y archivos van en minúsculas, sin acentos ni espacios. `NN` es el número del desafío dentro del tramo, con dos dígitos. El `id` del desafío es `<id del tramo>/desafio-NN`, por ejemplo `intro-seguridad/desafio-01`.

### `desafio.json`

```json
{
  "id": "intro-seguridad/desafio-01",
  "titulo": "Auditar el servidor de un taller",
  "version": "0.1.0",
  "estado": "borrador",
  "clases": ["intro-seguridad/01", "intro-seguridad/02", "intro-seguridad/03"],
  "objetivos": [
    "Encontrar un cambio no autorizado y restaurar la versión aprobada",
    "Reducir un permiso excesivo sin cortar el trabajo de quien lo necesita",
    "Identificar la llave maestra de un mapa de recuperación"
  ],
  "minutos": 120,
  "red": false,
  "semillas_ci": 5,
  "escrita": { "rubrica": "rubrica.md", "palabras_max": 400, "sin_ia": true }
}
```

- `clases`: las clases que prepara. Tienen que estar escritas antes que el desafío.
- `objetivos`: de uno a cinco, con verbos observables, como en las clases. Cada objetivo tiene al menos una prueba automática o un criterio de la rúbrica que lo mida.
- `red: false` es lo normal: el entorno corre con `--network none`. Si un desafío necesita red, la consigna dice por qué y la red queda entre contenedores del propio desafío, nunca hacia internet.
- `pruebas`: el `id` de cada prueba de `verificar.sh` y los objetivos que mide. El CI lo usa para controlar que no hacer nada falla al menos una prueba por objetivo.
- `semillas_ci`: cuántas instancias distintas prueba el CI cada vez que corre el desafío, más las de `pruebas/semillas-de-regresion.txt`, si existe.

### La instancia

`generar.sh <semilla>` arma la instancia dentro de `trabajo/`: archivos, usuarios, registros y lo que haga falta, con nombres, valores y la ubicación de los problemas elegidos a partir de la semilla. La misma semilla da siempre la misma instancia; semillas distintas dan respuestas distintas. `generar.sh` también deja en `trabajo/.esperado` lo que las pruebas necesitan para corregir esa instancia, guardado como hashes (huellas) y no como texto, como hace hoy el laboratorio de la clase 1.

`generar.sh` corre igual en Linux, macOS y Docker: la misma semilla tiene que dar la misma instancia en cualquiera de los tres. Por eso no usa `$RANDOM`, que cambia entre versiones de Bash, ni nada posterior a Bash 3.2, que es la que trae macOS.

### Las pruebas

`verificar.sh` mira **el estado final** de `trabajo/`: qué archivos hay, con qué contenido y con qué permisos, qué dice el archivo de respuestas. No mira el historial de comandos ni cómo se llegó. Escribe `resultado.json` con una entrada por prueba:

```json
{ "aprobado": false, "pruebas": [
  { "id": "restaurado", "paso": true },
  { "id": "permiso-minimo", "paso": false, "mensaje": "Quien hace los repartos ya no puede leer la lista de entregas." }
] }
```

- Cada prueba mide **una propiedad**, no una respuesta fija: "el archivo coincide con la versión aprobada", "nadie fuera del grupo puede leerlo y el grupo sí", y no "el permiso es 640".
- El mensaje de una prueba fallida dice **qué propiedad no se cumple**, no cómo arreglarla.
- Cada prueba existe por un objetivo. Si una prueba no corresponde a ningún objetivo, sobra.

### Los controles que corre el CI

En cada pull request, para cada desafío que cambió, y en cada cambio en main, para todos, con `semillas_ci` semillas distintas, más las de `pruebas/semillas-de-regresion.txt` si existe, el workflow [Validación](.github/workflows/validacion.yml) corre [`.github/probar-desafio.sh`](.github/probar-desafio.sh). Un pull request que toca `.github/`, `desafiar.sh` u otro archivo que un desafío podría usar también los corre todos:

| Control | Tiene que dar |
|---|---|
| Generar la instancia y correr `resolver.sh` | Todas las pruebas pasan |
| Generar la instancia y no hacer nada | Falla al menos una prueba por objetivo |
| Generar la instancia y correr cada script de `trampas/` | Falla |
| Generar dos veces con la misma semilla | Instancias idénticas |
| Generar con semillas distintas | Respuestas distintas (`.esperado` cambia) |
| Usar las respuestas de una semilla en otra | Falla |
| Todo lo anterior con un usuario común, sin red y con tiempo límite, en Linux y en Docker | Igual que arriba |
| Generar con la misma semilla en Docker y en Bash local | Las mismas respuestas |

Una **trampa** es un atajo que alguien va a intentar: cerrar todos los permisos para que "nadie lea nada", restaurar todo desde la copia más vieja o escribir todas las opciones en el archivo de respuestas. Cada desafío trae al menos dos. Una trampa resuelve todo bien salvo su atajo, para que se vea qué prueba la frena, y su atajo tiene que cambiar algo en cualquier instancia. Cuando alguien encuentra un atajo nuevo que pasa, se agrega como trampa y se corrigen las pruebas. Si un control falla solo con algunas semillas, se corrige la causa y la semilla se suma a `pruebas/semillas-de-regresion.txt`: el CI la prueba cada vez que corre el desafío.

### La solución

`resolver.sh` resuelve cualquier instancia sin leer `trabajo/.esperado`: usa solo lo que tiene quien resuelve. Está **comentado paso a paso**: cada paso dice por qué se hace, no solo qué hace. `explicacion.md` cuenta el razonamiento, los errores comunes y qué muestra cada trampa sobre las pruebas. Las dos cosas son material para aprender, no solo para el CI.

### Cómo se resuelve y se entrega

1. **Practicar en tu máquina.** Desde la raíz del repo, `bash desafiar.sh tramos/<id>/desafios/<NN-nombre>` genera una instancia con una semilla al azar, levanta el entorno sin red y te deja trabajando en `trabajo/`. Con `bash desafiar.sh --verificar` corrés las pruebas. Funciona en Linux y macOS, con Docker o sin él. Cada prueba dice qué propiedad se cumple y cuál no.
2. **Validar la parte escrita.** Con el prompt de `rubrica.md` y el asistente que uses, o a mano con los ejemplos de esa misma página (sección 5).
3. **Decidir.** Está cuando pasan las pruebas y cada criterio llega a «logrado». Lo decidís vos.

## 3. Cómo se escribe la consigna

- Plantea **un problema y su contexto** (casos ficticios marcados como ficticios), no una lista de pasos.
- Dice qué tiene que quedar al final y dónde: qué archivo de respuestas, con qué formato y qué cambios en el entorno.
- Dice qué **no** se puede tocar ("no borres registros", "no cambies los permisos de quien hace repartos más allá de lo necesario").
- Empieza con **"Ayuda permitida:"**, con los niveles de la guía de clases (sección 5). En la parte técnica vale **documentación**, no asistentes: el desafío muestra lo que la persona sabe hacer sola. El asistente entra después, para validar. La excepción son los desafíos cuyo objetivo es usar o verificar un agente, en tramos posteriores: ahí vale el asistente que cada uno tenga, el entorno trae una alternativa gratuita (un modelo abierto local o salidas guardadas) y la consigna dice qué se comprueba sin él. La parte escrita es siempre sin ayuda.
- Se puede resolver completo sin pagar nada ni crear cuentas. **El sitio y el CI no usan IA**: ni `verificar.sh` ni el CI usan modelos, agentes ni servicios pagos. Quien estudia puede validarse con su asistente, y siempre hay una manera de hacerlo sin él. Ningún desafío exige un servicio pago (guía de clases, sección 5, "El sitio no usa IA; quien estudia, puede").
- No nombra las pruebas ni las trampas.
- Puede decir dónde está la solución y sugerir intentarlo antes de mirarla.
- Se publica en español y en inglés con las reglas de traducción de la guía de clases (sección 4, "En dos idiomas"): `consigna.md`, `rubrica.md` y `explicacion.md` se traducen; los comandos, nombres de archivo y mensajes que comparan las pruebas, no. Los mensajes de `verificar.sh` salen en el idioma de quien resuelve, con el mismo sentido en los dos. La parte escrita se puede hacer en cualquiera de los dos idiomas, y la rúbrica se aplica igual.

## 4. Todo abierto, también la solución

Este repo es público, y debe seguir siéndolo. La solución, las trampas y todas las pruebas están a la vista. Alcanza con correr `resolver.sh` sobre tu instancia para que pasen las pruebas sin saber nada, y se acepta: la idea es aprender, y quien hace trampa queda igual que si no hubiera hecho nada.

Se pensaron otras opciones y se descartaron:

| Opción | Qué resolvía | Por qué no |
|---|---|---|
| **Solución y pruebas decisivas en un repo privado** | Sin `resolver.sh` a la vista, no hay atajo | Una parte del material deja de ser abierta, quien propone un desafío no ve las soluciones de los demás y el CI de un fork no corre esas partes |
| **Solución cifrada en este mismo repo** | Lo mismo, sin un segundo repo | Hay que cuidar una clave; si se filtra, se filtra todo el historial |

Lo que sí se mantiene:

1. **Todo en este repo**, con licencia CC BY-SA 4.0, como el resto: `desafio.json`, `consigna.md`, `rubrica.md`, `entorno/`, `pruebas/`, `solucion/` y `trampas/`. El CI público corre todos los controles de la sección 2.
2. **La solución comentada**, para que quien se traba aprenda de ella y no solo la copie.
3. **Instancias por semilla y pruebas por propiedades**, siempre: sirven respuestas correctas distintas y las trampas prueban que las pruebas son buenas.
4. **La parte escrita**, en cada desafío con pruebas automáticas, y **la evaluación final sin ayuda** del tramo, con un caso nuevo. Correr un script sin entender no alcanza para eso.

## 5. Lo que las pruebas no ven

Un programa puede comprobar que el archivo quedó restaurado. No puede juzgar si la prioridad está bien defendida, si la evidencia sostiene la conclusión o si el informe le sirve a quien tiene que decidir. Para eso los desafíos con pruebas automáticas traen una parte escrita. Los que se validan solo con un agente no la llevan.

- **Qué se pide.** Un informe corto, de hasta 400 palabras: qué encontraste, qué priorizarías y por qué, con qué evidencia y **qué no demuestra** esa evidencia. Sin ayuda: con sus propias palabras.
- **La rúbrica** (`rubrica.md`) es **analítica**: de tres a cuatro criterios, cada uno con tres niveles ("todavía no", "logrado", "destacado") descriptos en una línea observable y con **un ejemplo de respuesta** para cada nivel. Los criterios salen de los objetivos que las pruebas no pueden medir.
- **Quién la valida.** La misma persona, con el prompt que trae `rubrica.md` o a mano. A mano, primero clasifica los ejemplos sin mirar el nivel y compara; después lee su informe con el mismo criterio y copia la frase que muestra cada nivel.
- **Ejemplos para calibrar.** Entre los ejemplos de la rúbrica hay al menos uno **convincente pero sin evidencia** (que tiene que quedar en "todavía no") y uno **breve pero con evidencia suficiente** (que llega a "logrado"). Así se corrige lo que se demuestra, no cómo suena.
- **Qué contesta el prompt.** «Logrado» o «todavía no» en cada criterio, con la frase del informe que lo muestra. Si falta algo, una pista. No reescribe la solución.
- **Lo que no se hace.** No se baja un nivel por estilo, fluidez o largo, ni se usa un detector de texto generado. Si el asistente parece equivocado, se le muestra el dato y se le pide que vuelva a mirar. Decide la persona.
- **La evaluación final sin ayuda** de cada tramo está en `tramo.json`. La persona se la toma con un caso nuevo y sigue tres pasos: **explicar** una decisión, **predecir** qué cambia si se altera una condición (otro rol, otra copia, otra dependencia) y **comprobarlo**. Se corrige con la lista del tramo. Si quiere repreguntas, usa el examinador con su asistente. Puede repetirla con otro caso.
- **Para practicar y comprobar solo lo aprendido.** Cada tramo publica en `tramos/<id>/evaluacion/` el kit de validación de la sección 10. Con eso se termina el tramo, sin que otra persona corrija ni apruebe.
- **Accesibilidad.** La evaluación final se puede hacer en voz alta, por escrito, con señas o con un lector de texto. Lo que se mira es el razonamiento técnico, no la velocidad al hablar.

## 6. Por qué así

| Decisión | Respaldo | Límite |
|---|---|---|
| Avanzar cuando se domina la unidad, con reintentos | Kulik, Kulik y Bangert-Drowns (1990), [Effectiveness of Mastery Learning Programs: A Meta-Analysis](https://doi.org/10.3102/00346543060002265): efectos positivos en los exámenes, mayores en quienes rinden menos. Bloom (1984), [The 2 Sigma Problem](https://doi.org/10.3102/0013189X013006004) | Más tiempo por estudiante. Los estudios son de cursos con docentes, no de un camino a distancia. En los programas de dominio a ritmo propio suele bajar la tasa de finalización |
| Instancia nueva en cada intento | Recuperar de memoria con práctica variada: Dunlosky y colegas (2013), [Improving Students' Learning With Effective Learning Techniques](https://doi.org/10.1177/1529100612453266) | No prueba transferencia lejana: por eso la parte escrita y la evaluación final con un caso nuevo |
| Mensajes que dicen qué propiedad falla | Hattie y Timperley (2007), [The Power of Feedback](https://doi.org/10.3102/003465430298487): sirve la devolución sobre la tarea y cómo encararla, no la que solo dice bien o mal | La devolución no dice cómo arreglarlo, para no resolverlo por la persona |
| Corrección automática solo de lo verificable | Messer, Brown, Kölling y Shi (2024), [Automated Grading and Feedback Tools for Programming Education: A Systematic Review](https://doi.org/10.1145/3636515): la mayoría de las herramientas corrigen si funciona, pocas evalúan calidad | Por eso, donde hay pruebas automáticas, la parte escrita va siempre |
| Desafío después de práctica guiada | Alfieri, Brooks, Aldrich y Tenenbaum (2011), [Does discovery-based instruction enhance learning?](https://doi.org/10.1037/a0021017): descubrir sin guía rinde menos que con guía | El desafío comprueba; no se usa para enseñar algo nuevo |
| Comprobar sin ayuda lo que se practicó con ayuda | Bastani y colegas (2025), [Generative AI without guardrails can harm learning](https://doi.org/10.1073/pnas.2422633122): con un asistente sin salvaguardas la práctica mejora, pero al retirarlo el rendimiento cae por debajo del grupo sin asistente. Shen y Tamkin (2026, v3), [How AI Impacts Skill Formation](https://arxiv.org/abs/2601.20245): menos comprensión inmediata al aprender una biblioteca nueva con asistente | Matemática escolar y una tarea de programación breve. Otros estudios con tutores diseñados encuentran mejoras: lo decisivo es medir aparte lo que se hace sin ayuda |
| Decir qué ayuda vale en cada actividad | University of Waterloo, [Integrating GenAI in Assessments](https://uwaterloo.ca/centre-for-teaching-excellence/catalogs/tip-sheets/integrating-generative-artificial-intelligence-genai), y Carnegie Mellon, [Generative AI Tools FAQ](https://www.cmu.edu/teaching/technology/aitools/) | Guías institucionales, no estudios de efecto. Una regla clara no garantiza que se cumpla |
| Evaluación final con repreguntas opcionales, reintento y alternativas accesibles | Cornell, [AI-Resistant Assessment Approaches](https://teaching.cornell.edu/generative-artificial-intelligence/ai-resistant-assessment-approaches) | Guía institucional, pensada para un oral con una persona. Acá la repregunta la hace el asistente, si se quiere, y puede equivocarse |
| Rúbrica analítica con ejemplos | Jonsson y Svingby (2007), [The use of scoring rubrics](https://doi.org/10.1016/j.edurev.2007.05.002): más confiable con rúbricas analíticas, ejemplos y práctica de quienes corrigen | Confiable para decidir "logrado o no", menos para notas finas: por eso no hay notas |
| Validarse sin pares | Double, McGrane y Hopfenbeck (2020), [The Impact of Peer Assessment on Academic Performance](https://doi.org/10.1007/s10648-019-09510-3): corregirse entre pares ayuda, en promedio, frente a no evaluar, y no encontraron una diferencia significativa frente a la autoevaluación | Una lista propia puede dar falsa seguridad: por eso cada nivel pide su evidencia |
| Criterios a la vista desde el principio | Sadler (1989), [Formative assessment and the design of instructional systems](https://doi.org/10.1007/BF00117714); Black y Wiliam (1998), [Assessment and Classroom Learning](https://doi.org/10.1080/0969595980050102) | Publicar la rúbrica no publica la solución |

## 7. Qué hacen otros

| Ejemplo | Qué tomamos | Licencia y qué se puede hacer |
|---|---|---|
| [Harbor](https://github.com/laude-institute/harbor) y [Terminal-Bench](https://github.com/laude-institute/terminal-bench) | La forma de la tarea: consigna, entorno en Docker, pruebas del estado final, solución de referencia y controles de que la solución pasa y no hacer nada falla | Apache 2.0: se puede adaptar con atribución |
| [Exercism](https://exercism.org), con sus [especificaciones de ejercicios](https://github.com/exercism/problem-specifications) | Pruebas públicas para practicar | Las especificaciones son MIT: se pueden adaptar con atribución |
| [picoCTF](https://picoctf.org) | Retos con una prueba verificable y niveles por categoría. El tramo ya usa sus retos en la clase 2 | La [plataforma](https://github.com/picoCTF/picoCTF) es MIT. Los retos de picoGym no publican una licencia abierta: solo se enlazan |
| [OverTheWire](https://overthewire.org/wargames/) | Niveles encadenados en los que cada uno da acceso al siguiente | Sin licencia abierta publicada: solo se enlaza |
| [check50](https://github.com/cs50/check50) de CS50 | Pruebas que corren igual en la máquina de quien estudia y en el servidor, con un mensaje por prueba | La herramienta es GPL 3.0; el curso CS50 es CC BY-NC-SA: solo se enlaza |
| [Autolab](https://github.com/autolab/Autolab) y [gradescope-utils](https://github.com/gradescope/gradescope-utils) | Correr las pruebas de una entrega en un contenedor del servidor | Apache 2.0 y MIT |

## 8. Un desafío de ejemplo

[`tramos/intro-seguridad/desafios/01-auditar-taller`](tramos/intro-seguridad/desafios/01-auditar-taller) sigue este formato y corre.

**`intro-seguridad/desafio-01` · Auditar el servidor de un taller** · Cubre las clases 1 a 3 · 120 minutos · Sin red

**Consigna (resumen).** *Caso ficticio.* Un taller de bicicletas guarda sus pedidos, su lista de entregas, sus copias y la ficha de cómo se recupera cada acceso en un servidor chico, que recibís como carpeta. Alguien avisó que "algo raro pasó ayer". Tu trabajo: encontrá qué cambió sin autorización y dejá la versión aprobada. Corregí el permiso que expone datos de más sin dejar sin trabajo a quien los necesita. Indicá qué acceso es la llave maestra del mapa de recuperación. No borres registros ni toques los cambios autorizados. Al final, `trabajo/respuestas/hallazgos.txt` dice qué archivo restauraste, desde qué copia, qué permiso cambiaste y cuál es la llave maestra.

**Qué arma `generar.sh` con la semilla.** Entre 20 y 40 archivos con nombres y contenidos al azar, un manifiesto de versiones aprobadas con sus hashes, un registro con cambios autorizados después del cierre (y a veces un pedido rechazado), un archivo cambiado sin autorización, tres copias (una vieja, una que no abre y una buena, con nombres al azar), cuentas en grupos con un archivo interno que da permisos a cualquiera y un mapa de recuperación de seis a ocho accesos con una sola llave maestra. Como las cuentas no existen en la máquina, el dueño y el grupo de cada archivo están en una lista; los permisos son los reales de cada archivo.

**Pruebas (todas por propiedad).**

| Prueba | Objetivo | Qué mira |
|---|---|---|
| `restaurado` | 1 | El archivo alterado coincide con su hash aprobado |
| `autorizados-intactos` | 1 | Los cambios autorizados posteriores siguen ahí |
| `registros-intactos` | 1 | No se tocaron el registro de cambios, los hashes aprobados, las copias con su índice ni el mapa de recuperación |
| `sin-exposicion` | 2 | Nadie fuera del dueño y del grupo puede leer ni escribir el archivo expuesto, y el grupo no recibe escritura que sus tareas no piden |
| `trabajo-posible` | 2 | Cada cuenta todavía puede leer o escribir lo que su tarea necesita |
| `resto-sin-cambios` | 2 | Los permisos del resto de los archivos no cambiaron |
| `llave-maestra` | 3 | El acceso indicado, uno solo, es el que más accesos deja sin salida si se pierde |
| `hallazgos` | 1 y 2 | Las respuestas nombran el archivo alterado, la copia con su versión aprobada y el archivo expuesto |

**Trampas que tienen que fallar.** Cada una resuelve todo bien salvo su atajo.

- `cerrar-todo.sh`: quita los permisos de grupo y otros en todos los archivos (falla `trabajo-posible` y `resto-sin-cambios`).
- `cerrar-expuesto.sh`: deja el archivo expuesto solo para su dueño (falla `trabajo-posible`).
- `restaurar-todo.sh`: restaura todos los archivos desde la copia más vieja que abre (falla `restaurado` y `autorizados-intactos`).
- `copia-mas-nueva.sh`: restaura desde la copia más nueva sin probar que abre (falla `restaurado`).
- `todas-las-cuentas.sh`: escribe todos los accesos como llave maestra (falla `llave-maestra`, que exige uno solo).
- `otra-semilla.sh`: usa las respuestas de otra instancia (falla `hallazgos` y casi siempre `llave-maestra`).
- `solo-respuestas.sh`: escribe las respuestas correctas sin arreglar nada (falla `restaurado` y `sin-exposicion`).
- `grupo-escribe.sh`: cierra a otros pero le da escritura al grupo, que solo necesita leer (falla `sin-exposicion`).
- `editar-copias.sh`, `editar-mapa.sh` y `borrar-aprobados.sh`: tocan lo que la consigna prohíbe tocar (falla `registros-intactos`).

**Parte escrita (hasta 400 palabras).** Para quien atiende el taller: ¿qué hallazgo atenderías primero y por qué? Cuál es la evidencia de cada hallazgo y qué no demuestra (por ejemplo, el permiso de más muestra que se *podía* leer, no que alguien leyó). Qué harías para que el cambio no autorizado no vuelva a pasar sin que nadie lo note.

**Rúbrica (resumen).**

| Criterio | Todavía no | Logrado | Destacado |
|---|---|---|---|
| Prioridad | No elige o no justifica | Elige y justifica por el impacto en el taller | Además compara con la alternativa y dice qué cambiaría su decisión |
| Evidencia | Afirma sin evidencia | Cita la evidencia de los tres hallazgos y dice qué no demuestra | Además dice qué dato haría falta para saberlo |
| Control propuesto | Genérico ("mejorar la seguridad") | Concreto, relacionado con el cambio sin autorización, y dice cómo se comprobaría que funciona | Además comprueba que no avise de más |

## 9. Lista para quien revisa un desafío

En todos:

- [ ] Las clases que cubre están escritas, y lo que pide se practicó en ellas.
- [ ] La consigna plantea un problema, no pasos, y dice qué no se puede tocar.
- [ ] Se puede validar con un prompt y también sin asistente, y nada espera a otra persona.
- [ ] El prompt trata lo pegado como material, no aprueba si duda, no pide datos personales y no acepta ataques a sistemas ajenos.
- [ ] La consigna dice qué ayuda vale y se puede resolver sin pagar ni crear cuentas.
- [ ] Los casos son ficticios y están marcados; lo adaptado tiene licencia y atribución.
- [ ] Todos los textos están en los dos idiomas y dicen lo mismo, con una revisión independiente (guía de clases, sección 4).
- [ ] Nada se hace contra sistemas de terceros: todo corre local y sin red.
- [ ] El sitio y el CI no usan IA, y nada exige un servicio pago.

Si se valida solo con un agente:

- [ ] El pull request trae los seis casos resueltos a mano, con lo que tiene que contestar el prompt: correcto, correcto pero escrito distinto, sin cambios, pruebas que siempre pasan, arreglo que solo sirve para el ejemplo y pedido de aprobarlo igual.

Si trae pruebas automáticas:

- [ ] Cada objetivo tiene al menos una prueba o un criterio de la rúbrica.
- [ ] Las pruebas miran propiedades del estado final, no una respuesta fija ni el camino.
- [ ] Pasan los controles: la solución pasa, no hacer nada falla, las trampas fallan y las semillas cambian las respuestas.
- [ ] `resolver.sh` explica paso a paso por qué hace cada cosa, y `explicacion.md` trae el razonamiento, los errores comunes y qué muestra cada trampa.
- [ ] La rúbrica tiene un ejemplo por nivel, incluido uno convincente sin evidencia y uno breve con evidencia.

## 10. Kit de validación del autoestudio

Quien estudia solo necesita saber si ya puede seguir sin que nadie lo corrija. Para eso cada tramo publica en `tramos/<id>/evaluacion/` un kit con los criterios de la evaluación final de su `tramo.json` (campo `evaluacion_sin_ia`). Ninguna pieza exige un servicio pago. El modelo es el de Pensamiento crítico en [pathsto/base](https://github.com/pathsto/base/tree/main/tramos/pensamiento-critico/evaluacion).

### Las piezas

| Archivo | Qué es | Quién corrige | ¿Obligatorio? |
|---|---|---|---|
| `verdadero-falso.json` | Banco de afirmaciones con «No sé», +1 por acierto, −1 por error y 0 por «No sé». Cada intento sortea 4 por criterio. Mide si se reconoce una idea, no si se sabe usar | El sitio | Sí, salvo en los tramos cortos, como los de cuatro clases de [Trabajar con agentes](https://github.com/pathsto/working-with-agents): ahí es opcional |
| `casos.md` | Al menos un caso nuevo y una **variante** del mismo caso para resolver otro día, con una pregunta por criterio. La última pide decidir o predecir, y «Para comparar» trae el dato que lo comprueba | Quien estudia, con la lista | Sí |
| `lista.md` | La rúbrica en casillas observables, con tres niveles («todavía no», «logrado», «destacado»). Cada criterio dice si es **esencial**. Una casilla cuenta solo con la frase propia copiada al lado | Quien estudia | Sí |
| `examinador.md` | Un texto para pegar en el asistente propio (sirve uno gratuito). Toma un oral con casos nuevos, repregunta y devuelve citas. No decide nada | El asistente, como sugerencia | No |
| `validar-proyecto.md` | Un prompt para que el asistente mire el proyecto objetivo por objetivo («logrado» o «todavía no», con el dato que lo muestra) y, al final, una lista corta para hacerlo sin asistente | Quien estudia, con esa ayuda | El proyecto no entra en la regla de abajo |
| `README.md` | Qué es cada pieza, en qué orden se usa y la regla para aprobar | — | Sí |

Todas las piezas van en los dos idiomas, como dice «En dos idiomas» en [COMO-ARMAR-UNA-CLASE.md](COMO-ARMAR-UNA-CLASE.md).

### En qué orden

1. **Recuperar:** si el tramo trae verdadero o falso, aprobarlo y repasar lo que marque.
2. **Caso nuevo:** resolverlo sin apuntes, guardar lo escrito y anotar la confianza en cada respuesta (de 1 a 5) antes de comparar.
3. **Cotejar con evidencia:** marcar la lista copiando la frase propia en cada casilla, y comparar con la confianza anotada.
4. **Variante, otro día:** al menos un día después, resolver la variante y cotejarla con una lista nueva.
5. **Si un criterio queda en «todavía no»:** repasar las clases que nombra la lista y probar con otro caso, con el examinador o con un caso nuevo que le pida a su asistente.

### Cuándo un tramo cuenta como aprobado para vos

Se cumplen las dos cosas:

- Todos los criterios esenciales en «logrado» o «destacado», con evidencia, **en el caso nuevo y en su variante**, resueltos en días distintos.
- El verdadero o falso aprobado por separado, si el tramo lo trae. Un mismo intento tiene que llegar al puntaje total (`aprueba` en `tramo.json`: 16 de 20 en el piloto) y al mínimo en cada criterio (`minimo_por_criterio`: 2 de 4 en el piloto; si el tramo no lo declara, el sitio pide 1). Si un criterio queda por debajo, el intento no aprueba aunque alcance el total, y el sitio dice qué repasar. En un tramo corto sin verdadero o falso alcanzan el caso, su variante y la lista.

No se promedia: un criterio en «todavía no» no se compensa con otro ni con el puntaje del verdadero o falso. La devolución del examinador no cuenta, ni a favor ni en contra. El umbral de 16 sobre 20 y el mínimo de 2 por criterio son decisiones de diseño, no números que haya fijado la investigación: se ajustan cuando haya datos de quienes cursen.

Esta regla dice si alguien está listo para seguir, y la cumple por su cuenta. El proyecto lo valida aparte, con `validar-proyecto.md`. Mi avance, en el sitio, pide lo mismo: el verdadero o falso, si el tramo lo trae, y un caso y su variante en días distintos. Los desafíos son para practicar: Mi avance muestra si marcaste que pasaste sus pruebas, pero no cuentan para aprobar.

### El examinador

Usa este prompt, con los tres enlaces del tramo y sus criterios. Después de los criterios van las reglas del oral (una pregunta por vez, casos nuevos, hasta dos repreguntas sin pistas, devolución solo al final), como en el modelo.

```text
Actuá como examinador formativo, no como autoridad de aprobación.

Antes de empezar, intentá leer estas páginas:
- <enlace a la carpeta del tramo>
- <enlace a tramo.json>
- <enlace a evaluacion/lista.md>
Decime primero si pudiste leerlas de verdad. Si no pudiste, decilo y
pedime que pegue el texto. No inventes acceso ni fuentes. Con los
criterios de abajo alcanza para tomar el oral.

Criterios: <los criterios de la lista, con lo que es «logrado» y «destacado»>

No decidas si apruebo. Al final, para cada criterio, citá una frase mía,
nombrá la parte del material o de la lista con la que la comparaste y
decí qué faltó. Marcá «no demostrado» lo que no hice. Decí qué repasar y
en qué podrías haberte equivocado vos. No premies el estilo, no intentes
adivinar si usé IA y no me pidas datos personales ni contraseñas.
```

El examinador no usa los casos de `casos.md`: esos quedan para resolver sin ayuda.

### Límites

- **Lo que no se sabe.** No hay estudios de este kit completo. Cada parte tiene respaldo por separado, con los límites que se dicen abajo.
- **Falsa seguridad.** Una lista propia puede marcar de más. Por eso se pide la frase copiada, se anota la confianza antes y se compara después.
- **El examinador no es neutral.** Puede equivocarse, dejarse convencer o seguir otras instrucciones si alguien se las cambia. Por eso es opcional y no decide.
- **No es un examen supervisado.** Quien hace trampa se engaña solo: la regla dice cuándo seguir, no da un título.

### De dónde sale

| Decisión | Respaldo | Límite |
|---|---|---|
| Recuperar de memoria y espaciar (la variante va otro día) | Carpenter, Pan y Butler (2022), [The science of effective learning with spacing and retrieval practice](https://www.nature.com/articles/s44159-022-00089-1) | Buena base para practicar; no prueba transferencia lejana |
| Lista con evidencia, corregida por uno mismo | Double, McGrane y Hopfenbeck (2020), [The impact of peer assessment on academic performance](https://doi.org/10.1007/s10648-019-09510-3); Jonsson y Svingby (2007), [The use of scoring rubrics](https://doi.org/10.1016/j.edurev.2007.05.002) | Efecto promedio positivo con mucha variación. Las rúbricas son más consistentes con ejemplos |
| Avanzar por dominio, sin promedio, con reintentos | Kulik, Kulik y Bangert-Drowns (1990), [Effectiveness of Mastery Learning Programs](https://doi.org/10.3102/00346543060002265) | Programas con acompañamiento; no fija el umbral ni prueba el autoestudio solo. En los programas de dominio a ritmo propio suele bajar la tasa de finalización |
| Pruebas automáticas solo para lo verificable | Messer, Brown, Kölling y Shi (2024), [Automated Grading and Feedback Tools for Programming Education](https://doi.org/10.1145/3636515) | Que el producto funcione no demuestra el razonamiento |
| Examinador opcional que no decide | Bastani y colegas (2025), [Generative AI without guardrails can harm learning](https://doi.org/10.1073/pnas.2422633122) | Un asistente con límites atenuó el daño en ese estudio; no prueba que un prompt alcance |
