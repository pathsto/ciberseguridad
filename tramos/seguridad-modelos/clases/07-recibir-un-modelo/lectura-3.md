# Una regla para recibir

## Qué agrega una firma

Con un hash hay que confiar en el lugar donde se lo leyó. Una **firma digital** cambia eso. Quien publica tiene dos claves: con la **privada**, que no muestra, firma el manifiesto; con la **pública**, cualquiera comprueba la firma.

Si la comprobación sale bien, dice dos cosas: firmó alguien que tiene esa clave privada, y lo firmado no cambió desde entonces. Y deja una pregunta: ¿esa clave pública es de quien creés? Si vino en la misma carpeta que el modelo, estás como al principio. También se consigue por otro camino.

## Lo que ninguno de estos controles dice

El club de relojes (caso ficticio) hizo todo bien. El archivo es safetensors, el manifiesto coincide con el de la página y la firma vale. ¿El modelo anda?

No se sabe. La autora pudo entrenarlo con grabaciones mal etiquetadas, o con relojes de otro tipo. Publicó ese modelo, y ese es el que llegó. La especificación de firma de la OpenSSF lo dice con claridad: una firma no garantiza la calidad de un modelo, y uno bien firmado puede dar resultados equivocados.

| Pregunta | Con qué se contesta |
| --- | --- |
| ¿Cargarlo ejecuta algo? | El formato y la lista de instrucciones |
| ¿Es el que se publicó? | El manifiesto, y su hash por otro camino o una firma |
| ¿Se comporta bien? | Probarlo con casos propios |

Las dos primeras se contestan **antes** de cargarlo. La tercera, después.

## La versión exacta

La autora corrige y vuelve a publicar: 3.1, 3.2, 3.3. Las tres son auténticas. Si el programa del club carga «la última», un día va a usar un modelo que nadie probó, sin que nadie haya tocado nada.

Por eso se anota **la versión exacta y el hash de su manifiesto**. Si después conviene la nueva, entra como si fuera otro modelo: se controla y se prueba de nuevo.

## Una regla de ingreso

Una regla de ingreso sirve si otra persona puede seguirla y llegar a la misma decisión. Contesta:

1. qué modelo se pide, de quién y qué versión exacta;
2. de dónde sale el hash, o la clave para la firma;
3. qué se comprueba, y que todo eso va antes de cargar;
4. qué formato se acepta;
5. qué se hace si algo no coincide;
6. qué queda sin saber.

El punto 5 se decide antes, con calma. Si algo no coincide, no se carga. Puede ser una bajada cortada: se baja de nuevo y se compara otra vez. Si sigue igual, se le pregunta a quien lo publicó.

## Ahora decidí vos

Sin ayuda. Le llega al club la versión 3.3:

- `modelo.safetensors`, `sonidos.txt` y `leer.py`, los tres en el manifiesto;
- todo coincide con el manifiesto, y su hash es el que muestra la página para la 3.3;
- el club probó la 3.2 con 40 grabaciones propias, y no probó la 3.3.

Alguien escribe: «Es auténtico y no ejecuta nada. Reemplacemos la 3.2 hoy mismo». Anotá qué está probado, qué no, y qué harías antes. Lo vas a comparar en el chequeo.

## Para llevarte

- Cargar un pickle es ejecutar sus instrucciones. Se lo mira con `pickletools`, sin cargarlo.
- Safetensors guarda números y no instrucciones. No dice nada de los otros archivos de la carpeta ni de si los números son buenos.
- Un manifiesto muestra qué cambió, qué falta y qué sobra. Si vino en la misma carpeta, su hash se compara con uno conseguido por otro camino, o se verifica una firma.
- Se acepta una versión exacta. Y que sea la publicada no dice que se comporte bien.

> **Fuentes:** qué comprueba una firma y qué no, en «What is Model Signing?» y «What Model Signing is NOT» de la [especificación OpenSSF Model Signing](https://github.com/ossf/model-signing-spec), de la OpenSSF. Solo enlace; contado con palabras propias. Que una firma prueba integridad y origen, no que el modelo sea seguro, está también en [LLM04:2026 Supply Chain](https://genai.owasp.org/llm2026/llm042026-supply-chain/), del OWASP GenAI Security Project, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: traducción, resumen y ejemplos propios. La regla y el caso son propios.
