# Hasta dónde llega una prueba

## Tres maneras de verse

Las fallas de uso no se muestran todas igual:

| Cómo se ve | Ejemplo | Qué hacés |
| --- | --- | --- |
| **Mirando el resultado** | Dos copias con el mismo nonce | Comparar lo que sale |
| **Armando la situación** | Un código secreto hecho con `random` | Ponerte en el lugar de quien ataca |
| **Leyendo el programa** | Una clave escrita en el código | Decir qué línea la delata |

**La segunda.** `random` calcula sus valores a partir de un número, la **semilla**. Con la misma semilla da lo mismo. Está pensado para simular, no para secretos. Un código hecho así se ve perfecto, y mil salen todos distintos. Para mostrarlo, fijá la semilla, pedí un código, volvé a fijarla y pedí otro.

**La tercera.** Una clave leída de un archivo y la misma clave escrita en el código cifran igual. Ningún resultado las distingue. Lo que cambia es quién la tiene: cualquiera que reciba el programa. Igual se puede probar algo: quitá la clave de donde tendría que estar. Si el programa cifra lo mismo, la sacó de otro lado.

## Pasar no dice que esté bien

Una frase elegida por una persona no sirve como clave tal cual. Hace falta una **función lenta con salt**, como Argon2id. El **salt** es un valor al azar que se guarda al lado y cambia en cada copia. La lentitud encarece cada intento de quien prueba frases.

Supongamos que tu prueba muestra que la frase sola ya no abre la copia. Alguien corrige con SHA-256 y un salt. SHA-256 es un hash: una cuenta rapidísima. La prueba pasa, y quien se lleve la copia puede probar millones de frases por segundo.

Una prueba dice que **esa** falla, vista de **esa** manera, no está. Por eso no se elige entre probar y leer: se hacen las dos cosas.

## Los casos que ya escribieron otros

No tenés que imaginar todos los casos. Un **vector de prueba** (*test vector*) es un caso publicado: trae la clave, los datos y qué tiene que pasar. **Wycheproof** es una colección pública y gratuita, con muchos casos que hay que rechazar. Para AES-GCM trae 81 marcados `ModifiedTag`: el **tag**, el código que comprueba la copia, está cambiado de distintas maneras. Un programa que mire solo una parte del tag aceptaría alguno.

Dos cuidados:

- **Pasalos por tu programa.** Si se los das directo a la biblioteca, probás la biblioteca. En el taller, ella rechaza los 81 y el programa los acepta.
- **Prueban lo que prueban.** Cada caso trae su nonce y su clave. No dicen nada sobre cómo elegís los tuyos.

## Corregir no es solo cambiar la línea

Sacar la clave del código no hace que quienes ya la vieron la olviden. Una clave expuesta deja de usarse para cifrar y se reemplaza por una nueva. Las copias viejas se abren con la anterior, en un lugar controlado, y se vuelven a cifrar. Lo que alguien ya se llevó, lo puede leer igual.

## Para decidir sin ayuda

Caso ficticio. Un museo del juguete da pases con un programa que usa `secrets`, el módulo de Python que sí es para secretos. Las pruebas necesitaban un pase conocido. Entonces el asistente agregó: si en la carpeta existe un archivo `modo-prueba`, el pase es `0000`. Las veinte pruebas pasan.

Antes del chequeo, escribí qué podría salir mal, qué comprobarías y en qué computadora. La lectura no lo resuelve.

## Para llevarte

- Una prueba vale por los programas malos que deja afuera. Que lo cifrado se abra no deja afuera a casi ninguno.
- Escribí la prueba antes de corregir y mirala fallar.
- Cada rechazo va con su control: lo mismo, sin el defecto, tiene que abrir.
- Lo que no se ve en el resultado se lee en el código. Y una clave expuesta se cambia, no se muda.

> **Fuente:** que `random` no es para seguridad, de la documentación de Python: [random](https://docs.python.org/es/3/library/random.html); solo se enlaza. Que una contraseña necesita una función que la convierta en clave, y preguntar si hay claves en el código, de [A04:2025](https://top10.owasp.org/2025/A04_2025-Cryptographic_Failures/), de OWASP Top 10, [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/deed.es). Argon2id y el salt, de la [guía de contraseñas de OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Los vectores, de [Wycheproof](https://github.com/C2SP/wycheproof), de C2SP y colaboradores, [Apache 2.0](https://github.com/C2SP/wycheproof/blob/main/LICENSE). Qué se hace con una clave expuesta, del §5.5 de la [SP 800-57 Parte 1](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-57pt1r5.pdf), de Elaine Barker (NIST), [dominio público en EE. UU.](https://www.nist.gov/open/license#techpubs). Cambios: paráfrasis, traducción y ejemplos propios.
