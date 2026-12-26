# Desafío 2 · Encontrar por qué unos datos guardados no están protegidos y corregirlo

Cubre las clases 5 a 8 y se resuelve con lo visto hasta la 8.

**Usa clases para profundizar en todo el desafío:** la 5, la 6, la 7 y la 8. Si hiciste solo las esenciales, dejalo para cuando hagas esas clases. Es para practicar y no frena nada.

Un club guarda sus datos con AES-256-GCM, y sus pruebas pasan. Encontrás por qué igual no están protegidos, leés una ficha sin tener la clave, corregís el programa y escribís las pruebas que faltaban. Validás tu trabajo con un agente o con la solución para comparar. No hace falta esperar a nadie.

- **Ayuda permitida: documentación.** Valen las lecturas de las clases, la [guía de contraseñas de OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html) y el manual de la biblioteca cryptography sobre [cifrado autenticado](https://cryptography.io/en/stable/hazmat/primitives/aead/) y [derivación de claves](https://cryptography.io/en/stable/hazmat/primitives/key-derivation-functions/), en inglés. El asistente entra recién para validar.
- **Dónde se hace.** En tu computadora. La parte 2 usa solo Python. Las partes 3 y 4 usan la biblioteca `cryptography`, versión 48.0.1 o posterior, la misma de las clases. Si no lograste instalarla, escribí el programa y las pruebas igual, seguilos en papel y anotá «leído» en lugar de «ejecutado».
- **Cuánto lleva.** Alrededor de tres horas. Es una estimación: todavía no la medimos. Podés cortar al terminar cualquier parte y no hay límite de intentos.
- **No bloquea nada.** Podés seguir con la clase 9 o con otro tramo aunque no lo hayas terminado.

## El caso

Caso ficticio. Un club de esgrima guarda en un archivo tres tablas: las **fichas** médicas, las **cuotas** y las **cuentas** para entrar a su página. El archivo está en un disco alquilado, donde entra gente que no es del club. Todos los lunes se hace una copia en el mismo disco.

La secretaria eligió una frase, y de ahí salen las claves. Esto es lo que el club cree que tiene:

1. Quien no tiene la clave no puede leer ninguna fila, aunque tenga copias de varios días y sepa qué decía una fila vieja.
2. La contadora recibe la clave de `cuotas` y nada más. Con esa clave no se pueden leer las fichas.
3. Una fila de `fichas` o de `cuotas` cambiada, o puesta en el lugar de otra, se rechaza al leerla.
4. A quien se lleve el archivo, cada frase y cada contraseña que pruebe le cuesta trabajo.
5. Si dos personas eligieron la misma contraseña, mirando la tabla no se nota.

El programa promete además que los datos van y vuelven bien. Eso sí lo cumple.

## Los archivos

- [`archivo.py`](archivo.py): el programa del club. Al correrlo dice «Las pruebas pasan».
- [`guardado.json`](guardado.json): lo que guardó ese programa, en la copia del lunes y hoy.
- [`pruebas.py`](pruebas.py): para tus pruebas. Trae una escrita.

Bajá los tres a una misma carpeta y abrí ahí la terminal. La instalación está en la [práctica de la clase 5](../../clases/05-cifrado-autenticado/practica.md). Con el entorno de esa clase, corré `python pruebas.py`: tiene que decir `pasa`.

## Qué hay que hacer

**1. Por qué no están protegidos.** Leé `archivo.py` y mirá `guardado.json`. Hay más de una falla. Para cada una escribí:

- qué promesa rompe, de la 1 a la 5;
- la línea del programa o el dato guardado que lo muestra;
- qué podría hacer alguien, y qué tiene que tener para hacerlo.

**2. Mostralo.** El lunes, la ficha 8 estaba impresa en la cartelera, a la vista de todos. Decía esto, en una sola línea:

```text
Ficha 8. Jimena, florete. Apta sin restricciones hasta diciembre de 2027.
```

Desde ayer dice otra cosa. Con `guardado.json` y ese texto, sin la frase ni ninguna clave, recuperá qué dice hoy. Entregá el texto, el programa que usaste y qué dos cosas de lo guardado lo hicieron posible. En `cifrado`, los últimos 16 bytes son el tag: no son texto.

**3. El programa corregido.** Corregí `archivo.py` para que cumpla las cinco promesas.

- Conservá las funciones, sus nombres y lo que reciben: `nuevo`, `clave_para`, `guardar`, `leer`, `alta` y `entra`. Así tus pruebas corren igual con los dos programas.
- Lo que haga falta guardar además de las tablas va adentro de `datos`.
- Usá funciones de la biblioteca o de Python. No escribas un algoritmo propio.

**4. Las pruebas que faltaban.** En `pruebas.py`, escribí pruebas que **fallen con el programa recibido y pasen con el tuyo**, para las promesas 1, 2, 3 y 5. Correlas con los dos y anotá qué dio cada una.

- Cuando la prueba busca un rechazo, tiene que mostrar también que lo mismo, sin el defecto, se acepta.
- La promesa 4 no se ve en ningún resultado. Decí qué línea tuya la cumple y de dónde sacaste los valores.

**5. Lo que ya estaba.** El programa nuevo no arregla solo lo guardado. Decidí qué hacés con las filas, con las cuentas y con la frase, y qué ya no se puede arreglar si alguien se llevó la copia del lunes.

## Qué tenés que lograr

1. **Encontraste las fallas,** con la línea o el dato que muestra cada una, y leíste la ficha 8 (partes 1 y 2).
2. **Tu programa cumple las cinco promesas** y los datos siguen yendo y viniendo (parte 3).
3. **Tus pruebas separan** el programa malo del bueno (parte 4).
4. **Sabés qué hacer con lo guardado** y qué no se recupera (parte 5).

## Qué entregás

Un solo texto con las cinco partes: la tabla de fallas, el texto recuperado con su programa, `archivo.py` corregido, tus pruebas con lo que dieron y tus decisiones.

## Validá tu trabajo

### Con un agente

1. Abrí [`validador.md`](validador.md) y copiá el texto entero. En GitHub, usá el botón *Copy raw file*. **Hacelo cuando tengas tu trabajo terminado:** adentro están los resultados.
2. Pegalo en el asistente que uses. Sirve uno gratuito. Cuando te pida el trabajo, pegá tus cinco partes, sin datos personales ni contraseñas verdaderas.
3. Por cada objetivo contesta **«logrado»** o **«todavía no»**, con un caso concreto. Si falta algo, te da una pista y no la solución. Corregí y volvé a pegar tu trabajo entero.

**El agente puede equivocarse**, también cuando suena seguro: puede decir que corrió algo sin tener la biblioteca, o aprobar de más. No le creas sin mirar:

- **Si dice que tu programa falla,** pedile el caso, paso por paso. Escribilo como una prueba y correla.
- **Si dice que una prueba tuya no muestra nada,** pedile qué programa malo la pasa igual. Hacé ese cambio en el tuyo y probá.
- **Si discute un valor,** como el costo de una función lenta, buscalo en la guía.
- Si no coincide con lo que dijo, vale lo que comprobaste. Mostráselo y pedile que revise.
- Si inventa reglas, te da la solución o sigue confundido, empezá un chat nuevo o validate sin agente.

### Sin un agente

Usá [`comparar.md`](comparar.md). Trae las fallas, el texto recuperado, un programa que cumple, las pruebas y versiones falladas. Alcanza para cerrar el desafío. Abrilo cuando tengas tu trabajo terminado.

## Cuándo está cumplido

Lo decidís vos. Está cumplido cuando **los cuatro objetivos quedan en «logrado»** y comprobaste un caso concreto de cada uno. No se promedia: si uno queda en «todavía no», corregí y volvé a validar.

## Si te trabás

- **No ves nada raro en lo guardado.** Compará los nonces de las dos tablas y de los dos días. Después mirá la tabla de cuentas. Volvé a la [lectura 1 de la clase 6](../../clases/06-nonces/lectura-1.md).
- **Lo recuperado sale ilegible.** Se combinan bytes, no letras: pasá los hexadecimales con `bytes.fromhex` y el texto con `.encode()`. Fijate que las dos filas sean la 8, una del lunes y otra de hoy.
- **`InvalidTag` con una fila sana.** Al leer hay que pasar los mismos datos asociados que al guardar, byte por byte, y derivar la misma clave. Si hay un salt al azar, tiene que quedar guardado.
- **No sabés qué función va con la frase.** Preguntate quién la eligió. Volvé a la [lectura 3 de la clase 8](../../clases/08-derivar-claves/lectura-3.md).
- **Tu prueba pasa con los dos programas.** No muestra la falla que buscabas. Escribí primero qué haría la persona que se aprovecha.
- **Pasaron veinte minutos y no avanzás.** Dejalo y volvé otro día, o abrí `comparar.md` y leé solo la primera parte.

> **Fuente:** el caso, el programa y los datos son propios. Lo guardado lo escribió el mismo programa, el 23 de diciembre de 2026. La frase y las contraseñas se eligieron al azar y no se guardaron. Que un modelo puede presentar con seguridad algo falso está en [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), sección 2.2, en inglés.
