# Dos comprobaciones para un panel

La práctica suma 185 minutos en siete partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 3.

**Ayuda permitida: documentación** en las partes 1 a 6: los textos de la clase, el README del laboratorio y las páginas enlazadas. Sirve para buscar cómo se usa algo, no para que te den el resultado. En la parte 7, **sin ayuda**. Todo es gratis y sin cuenta, y no hace falta un teléfono.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

**Elegí una vía** y anotala:

- **Con Python:** en Linux, macOS o Windows, con Python 3.9.2 o posterior. Hacés todo. Las partes 1 a 3 no necesitan instalar nada más.
- **Sin instalar nada:** leés los mismos programas, escribís las mismas predicciones y usás las salidas guardadas del final. Junto a cada resultado anotá «leído», no «ejecutado».

No abras las salidas guardadas antes de escribir tu predicción. Los secretos y las claves son de prueba: no uses los de una cuenta tuya.

## 1. Calcular un código (35 min)

La **terminal** es una ventana donde escribís un comando, apretás Enter y leés la respuesta. En macOS y en Linux se llama Terminal; en Windows, PowerShell.

1. Conseguí el laboratorio: descargá [el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo.
2. Abrí la terminal y entrá en la carpeta. `cd` cambia de carpeta. Escribí `cd`, un espacio y la ruta hasta `tramos/seguridad-sistemas/labs/03-segundo-factor`, o arrastrá la carpeta a la ventana para que la escriba sola. Si la ruta tiene espacios, va entre comillas. Para confirmar, `ls` muestra los archivos: tiene que estar `totp.py`.
3. Leé el [§4.2 del RFC 6238](https://www.rfc-editor.org/rfc/rfc6238.html#section-4.2), que ocupa menos de una página. Un RFC es un documento público que describe cómo funciona un método o un protocolo de Internet. `X` es lo que dura un paso y `T0`, el momento desde el que se cuenta: acá, 30 segundos y cero. ¿En qué paso cae el segundo 59? ¿Y el 60?
4. Abrí `totp.py` con un editor de texto. La función `codigo` está completa. Esto es lo que puede ser nuevo:

   | En el programa | Qué hace |
   | --- | --- |
   | `paso.to_bytes(8, "big")` | Escribe el número de paso en 8 bytes, que son números del 0 al 255 |
   | `hmac.digest(secreto, …, funcion)` | Calcula el HMAC con el secreto. Devuelve una fila de bytes |
   | `resumen[-1] % 16` | Mira el último byte y se queda con un número del 0 al 15 |
   | `resumen[desde:desde + 4]` | Corta cuatro bytes a partir de esa posición |
   | `int.from_bytes(cuatro, "big") % 2**31` | Los junta en un solo número y descarta el primer bit |
   | `numero % 10**digitos` | Se queda con las últimas cifras |
   | `.zfill(digitos)` | Agrega ceros adelante si faltan |

5. **Seguí uno a mano.** Este comando muestra el HMAC del paso 1, con la posición de cada byte. `python` corre un programa; si tu terminal no lo encuentra, probá `python3` o, en Windows, `py`:

   ```sh
   python apendice_b.py --detalle
   ```

   Cada byte está en hexadecimal: dos signos, del 0 al 9 y de la `a` (10) a la `f` (15). El resto de dividir por 16 es el segundo signo. Mirá el último byte. ¿En qué posición empiezan los cuatro que se cortan? ¿Cuáles son?
6. Para terminar la cuenta, corré esto con tus cuatro bytes en lugar de `00000000`, todos juntos:

   ```sh
   python -c "print(int('00000000', 16) % 2**31 % 10**8)"
   ```

   Buscá el resultado en la primera fila de la [tabla del apéndice B](https://www.rfc-editor.org/rfc/rfc6238.html#appendix-B), donde dice SHA1.
7. Ahora escribí el renglón que falta en `paso_de`. En Python, `//` divide y descarta los decimales. `PERIODO` ya vale 30.
8. **La predicción.** `apendice_b.py` compara tu programa con los 18 valores del RFC: seis momentos y tres funciones, SHA-1, SHA-256 y SHA-512. ¿Cuántos van a coincidir? Corré `python apendice_b.py`. Si alguno dice `REVISAR`, mirá primero el valor de T: si está mal, está mal `paso_de`.

Sin instalar: **salidas A**. Escribí el renglón en papel.

**Para retomar:** guardá tu `totp.py` y la salida.

## 2. Dos lecturas en inglés (25 min)

1. Leé el [§5.2 del RFC 6238](https://www.rfc-editor.org/rfc/rfc6238.html#section-5.2). En estos documentos, `MUST NOT` es una prohibición y `RECOMMEND`, un consejo. Contestá:
   - ¿Cuántos pasos de demora aconseja aceptar, como mucho?
   - Si un tercero ve el código antes de que se use, ¿qué puede hacer y hasta cuándo?
   - ¿Qué está prohibido después de aceptar un código? ¿Es un consejo o una obligación?
2. Abrí la guía de passkeys de OWASP y leé [«Verify the Authentication Response»](https://cheatsheetseries.owasp.org/cheatsheets/Passkey_Security_Cheat_Sheet.html#verify-the-authentication-response). Es una lista de nueve puntos.
3. Abrí `decidir.py` y la función `atender`, al final de `passkeys.py`. Armá una tabla con los nueve puntos de OWASP y, para cada uno, dónde se mira: en `decidir.py`, en `atender` o en ninguno de los dos. Un punto puede tener partes en lugares distintos. ¿Qué le falta a este laboratorio para ser un sitio de verdad?

**Para retomar:** guardá tus respuestas y la tabla.

## 3. Aceptar un código una sola vez (30 min)

`codigos.py` está empezado: acepta solo el paso actual y no recuerda nada.

1. Corré `python check.py codigos`. Le manda casos a tu programa y marca con `REVISAR` los que contesta mal. Explicá con la lectura 1 por qué falla cada uno.
2. Agregá **primero** el paso anterior, y nada más. Antes de correr, predecí: ¿va a haber más marcas, menos o las mismas? Corré y explicá.
3. Ahora hacé que rechace un código ya aceptado. Lo que necesitás:
   - `cuenta["usados"]` es una lista. `x in lista` dice si está y `lista.append(x)` lo agrega.
   - Decidí **qué** anotar y **en qué momento**. Un código equivocado no tiene que gastar nada.
4. Cuando diga «Todo coincide», contestá:
   - ¿Cuánto tiempo sirve, como máximo, un código que nadie usó?
   - `usados` vive en la memoria del programa. ¿Qué pasa si el panel se reinicia 10 segundos después de aceptar un código?
   - ¿Qué control hace falta para que nadie pruebe códigos al azar? No está en este programa.

`bash check.sh codigos` hace lo mismo que `python check.py codigos`.

Sin instalar: leé `codigos.py` y las **salidas B**. Escribí la función en papel y seguí con el dedo los casos de la lista.

**Para retomar:** guardá tu `codigos.py` y las respuestas.

## 4. Diez respuestas de passkeys (20 min)

1. Para esta parte hace falta la biblioteca `cryptography`, porque Python solo no comprueba firmas ES384. Seguí «Instalarlo» en el README del laboratorio. Si no sale en 10 minutos, usá la vía sin instalar en lo que queda.
2. Corré `python diez_respuestas.py`. Cambia los desafíos y las claves en cada corrida, y las diez situaciones son siempre las mismas. Todas dicen ser de Omar, que tiene dos passkeys guardadas en su cuenta. `-35` es ES384 y `-7` es ES256.

   Lo que en la pantalla dice «RP ID» llega en realidad como una huella. El programa reconoce cuál de dos nombres es.
3. **La predicción.** Completá la tabla sin correr nada más:

   | Respuesta | ¿Se acepta? | Si no, ¿qué dato la frena? |
   | --- | --- | --- |
   | A | | |
   | … hasta la J | | |

4. ¿En cuántas pasa la firma? ¿Cuántas aceptarías? ¿Qué te dice la diferencia?

Sin instalar: **salidas C**.

**Para retomar:** guardá la tabla y la salida que miraste.

## 5. Escribir la decisión (35 min)

`decidir.py` ya mira el tipo y después acepta todo. Faltan siete pasos. Cada uno dice, entre comillas, qué tiene que devolver.

1. Corré `python check.py passkeys` y anotá cuántas marcas hay. Suma dos casos a los diez de antes.
2. Completá el paso del desafío, que está a medio escribir. Sacá el `#` y el espacio que lo sigue en los dos renglones: el `if` tiene que quedar alineado con el de arriba. Lo que el panel espera está en `esperado["desafio"]`.
3. Escribí los otros seis **de a uno**. Después de cada uno, predecí cuántas marcas quedan y corré otra vez. Lo que necesitás:
   - `datos` trae `"origin"`, `"huella_rp_id"` y `"banderas"`. `credencial["algoritmo"]` es el que se guardó al registrar la passkey.
   - `x not in lista` es lo contrario de `x in lista`.
   - `huella(esperado["rp_id"])` calcula la huella que tendría que llegar.
   - `datos["banderas"] & PRESENCIA` se queda solo con esa bandera: da cero si está en «no». Con `VERIFICACION` es igual.
4. Cuando diga «Todo coincide», corré `python diez_respuestas.py --decidir` y compará con tu tabla de la parte 4.
5. **Sacá un paso.** Poné un `#` adelante de los dos renglones del origen. Predecí cuántas marcas aparecen, corré `python check.py passkeys` y volvé a dejarlo como estaba. ¿Por qué la firma no frena esos casos?
6. Leé otra vez `atender`. Llega la misma respuesta buena dos veces seguidas en el mismo ingreso. ¿Qué pasa la segunda vez y por qué?

Sin instalar: leé `decidir.py` y las **salidas D**. Escribí los siete pasos en papel y decí qué devuelve tu versión con cada respuesta de las salidas C.

**Para retomar:** guardá tu `decidir.py` y las respuestas.

## 6. El mismo engaño (15 min)

`sitio_falso.py` usa tus dos programas. Es una demostración con llamadas a funciones: no abre ninguna página ni se conecta con nada.

1. Leelo. La función `navegador` resume la regla de la lectura 3.
2. **La predicción.** Va a imprimir cinco resultados: dos con un código y tres con una passkey. Escribí los cinco y corré `python sitio_falso.py`.
3. Contestá: ¿qué dato lleva la firma y no lleva el código? Si el panel ofrece «usar un código» a quien no puede usar su passkey, ¿qué va a pedir la página falsa?

Sin instalar: **salidas E**.

**Para retomar:** guardá tus respuestas. Si instalaste un entorno, al terminar la clase borrá la carpeta `trabajo`.

## 7. El mapa de las cuevas (25 min)

En papel y **sin ayuda**. Caso ficticio.

Un grupo de espeleología guarda en un sitio el mapa de sus cuevas. No es público, para que nadie entre sin preparación. El sitio es `https://mapa.cuevas.example`. El sábado, alguien descargó el mapa con la cuenta de Bruno.

| | Constancia |
| --- | --- |
| A | Registro del sitio, sábado: `21:03:11 bruno código acepta equipo-1` y `21:03:24 bruno código rechaza, ya usado equipo-2`. El equipo 2 es la computadora de Bruno. El 1 no se conoce |
| B | Bruno cuenta: «Abrí un enlace que me llegó por correo. La página decía que mi passkey no estaba disponible y que usara un código. Lo escribí y dio error. Fui al sitio de siempre y mandé el mismo código: seguía en la pantalla del teléfono cuando apreté Entrar» |
| C | En el historial de Bruno, a las 21:02:50: `https://mapa-cuevas.example/ingreso` |
| D | El sitio deja elegir entre passkey y código. Acepta el código del paso actual y el del anterior. Su reloj y el del teléfono de Bruno coinciden |
| E | El viernes probaron la comprobación de passkeys con doce casos, uno de ellos con otro origen. Los doce dieron lo esperado, y nada cambió desde entonces |
| F | El sábado no hay ningún ingreso con la passkey de Bruno. A las 21:05 la sesión del equipo 1 descargó el mapa. Sigue abierta |

Este es el informe que circula:

1. «Alguien copió la passkey de Bruno.»
2. «La comprobación de códigos falló: dejó entrar dos veces con el mismo código.»
3. «El código que usó el equipo 1 es el mismo que Bruno tenía en su teléfono.»
4. «Si esa página le hubiera pedido la passkey, habría pasado lo mismo, porque era una copia igual.»
5. «El sitio habría frenado este ingreso si aceptara solo el código del paso actual.»

Entregá:

- un dictamen de cada punto y con qué constancia: **correcto** si las constancias lo muestran, **equivocado** si alguna lo contradice, **sin sustento** si ninguna lo muestra ni lo contradice;
- la causa, en una frase;
- qué harías ahora mismo y qué cambiarías en el sitio;
- cómo comprobarías el cambio, con un caso que tiene que pasar y otro que no;
- qué no podés saber con estas constancias.

**Para retomar:** guardá tu dictamen antes de abrir la solución.

## Salidas guardadas para la vía sin instalar

Son salidas reales de este laboratorio, corrido por su `probar.sh` el 23 de diciembre de 2026 en Ubuntu 24.04, con Python 3.12.3 y cryptography 51.0.1.

**Salidas A.** Primero `apendice_b.py --detalle`:

```text
HMAC-SHA-1 del paso 1, en hexadecimal, con la posición de cada byte:
   0  1  2  3  4  5  6  7  8  9
  75 a4 8a 19 d4 cb e1 00 64 4e
  10 11 12 13 14 15 16 17 18 19
  8a c1 39 7e ea 74 7a 2d 33 ab
```

Después `apendice_b.py`, con `paso_de` ya escrito:

```text
59 segundos: T = 0000000000000001
  sha1    94287082  coincide
  sha256  46119246  coincide
  sha512  90693936  coincide
1111111109 segundos: T = 00000000023523EC
  sha1    07081804  coincide
  sha256  68084774  coincide
  sha512  25091201  coincide
1111111111 segundos: T = 00000000023523ED
  sha1    14050471  coincide
  sha256  67062674  coincide
  sha512  99943326  coincide
1234567890 segundos: T = 000000000273EF07
  sha1    89005924  coincide
  sha256  91819424  coincide
  sha512  93441116  coincide
2000000000 segundos: T = 0000000003F940AA
  sha1    69279037  coincide
  sha256  90698825  coincide
  sha512  38618901  coincide
20000000000 segundos: T = 0000000027BC86AA
  sha1    65353130  coincide
  sha256  77737706  coincide
  sha512  47863826  coincide
Coinciden 18 de 18
```

**Salidas B.** `check.py codigos`, con `codigos.py` como se entrega:

```text
bien     el segundo 59 está en el paso 1
bien     el segundo 60 está en el paso 2
bien     un código equivocado
bien     el código del paso actual, después de equivocarse
REVISAR  el mismo código, 4 segundos después. Se esperaba: False · Tu programa devolvió: True
bien     el mismo código, cuando ya es el del paso anterior
bien     el código del paso siguiente, cuando llega su momento
bien     el primer código otra vez, después de aceptar el siguiente
REVISAR  el código del paso anterior, sin usar. Se esperaba: True · Tu programa devolvió: False
bien     ese mismo código, 10 segundos después
bien     el código de dos pasos atrás
bien     el código de un paso que todavía no empezó
bien     un código que empieza con cero
Casos para revisar: 2 de 13
```

Con el paso anterior agregado y nada más, aparecen cuatro marcas: «el mismo código, 4 segundos después», «el mismo código, cuando ya es el del paso anterior», «el primer código otra vez, después de aceptar el siguiente» y «ese mismo código, 10 segundos después».

**Salidas C.** `diez_respuestas.py`:

```text
El panel espera: desafío foRLvX… · origen https://panel.anillado.example · RP ID panel.anillado.example
                 algoritmo -35 · presencia (1) y verificación de la persona (4)

A  tipo webauthn.get · desafío foRLvX… · banderas 5
   origen https://panel.anillado.example · RP ID panel.anillado.example
   algoritmo -35 · la firma pasa
B  tipo webauthn.get · desafío foRLvX… · banderas 5
   origen https://pruebas.panel.anillado.example · RP ID panel.anillado.example
   algoritmo -35 · la firma pasa
C  tipo webauthn.get · desafío foRLvX… · banderas 1
   origen https://panel.anillado.example · RP ID panel.anillado.example
   algoritmo -35 · la firma pasa
D  tipo webauthn.get · desafío iHX7HC… · banderas 5
   origen https://panel.anillado.example · RP ID panel.anillado.example
   algoritmo -35 · la firma pasa
E  tipo webauthn.get · desafío foRLvX… · banderas 29
   origen https://panel.anillado.example · RP ID panel.anillado.example
   algoritmo -35 · la firma pasa
F  tipo webauthn.get · desafío foRLvX… · banderas 5
   origen https://panel.anillado.example · RP ID anillado.example
   algoritmo -35 · la firma pasa
G  tipo webauthn.get · desafío foRLvX… · banderas 5
   origen https://panel.anillado.example · RP ID panel.anillado.example
   algoritmo -35 · la firma NO pasa
H  tipo webauthn.create · desafío foRLvX… · banderas 5
   origen https://panel.anillado.example · RP ID panel.anillado.example
   algoritmo -35 · la firma pasa
I  tipo webauthn.get · desafío foRLvX… · banderas 5
   origen https://panel.anillado.example · RP ID panel.anillado.example
   algoritmo -7 · la firma pasa
J  tipo webauthn.get · desafío foRLvX… · banderas 4
   origen https://panel.anillado.example · RP ID panel.anillado.example
   algoritmo -35 · la firma pasa
```

**Salidas D.** `check.py passkeys`, con `decidir.py` como se entrega. Dice qué se esperaba en cada caso: mirala después de completar tu tabla.

```text
bien     A, una respuesta correcta
REVISAR  B, hecha en otro origen con el mismo RP ID. Se esperaba: origen · Tu programa devolvió: acepta
REVISAR  C, sin verificación de la persona. Se esperaba: verificacion · Tu programa devolvió: acepta
REVISAR  D, con el desafío de ayer. Se esperaba: desafio · Tu programa devolvió: acepta
bien     E, correcta, de una passkey que tiene copia
REVISAR  F, con otro RP ID. Se esperaba: rpid · Tu programa devolvió: acepta
REVISAR  G, firmada con otra clave. Se esperaba: firma · Tu programa devolvió: acepta
bien     H, de registro, no de ingreso
REVISAR  I, con un algoritmo retirado. Se esperaba: algoritmo · Tu programa devolvió: acepta
REVISAR  J, sin presencia. Se esperaba: presencia · Tu programa devolvió: acepta
REVISAR  un origen que empieza igual y sigue. Se esperaba: origen · Tu programa devolvió: acepta
REVISAR  el mismo nombre en otro puerto. Se esperaba: origen · Tu programa devolvió: acepta
Casos para revisar: 9 de 12
```

**Salidas E.** `sitio_falso.py`, con los dos programas resueltos:

```text
Con un código
  Nadia escribe 987986 en https://panel-anillado.example
  8 segundos después, ese código llega al panel desde otra computadora: acepta
  2 segundos después, Nadia lo escribe en el panel verdadero: rechaza
Con una passkey
  La página falsa pide una firma para el panel. El navegador se niega: panel-anillado.example no puede pedir una firma para panel.anillado.example
  La página falsa la pide para su propio nombre. El navegador no tiene ninguna passkey para panel-anillado.example
  Si un navegador descompuesto firmara igual, el panel contesta: origen
```

> **Fuente:** las lecturas son el [RFC 6238](https://www.rfc-editor.org/rfc/rfc6238.html), de M’Raihi, Machani, Pei y Rydell, que solo se enlaza, y la [Passkey Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Passkey_Security_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cómo se cortan los cuatro bytes, del §5.3 del [RFC 4226](https://www.rfc-editor.org/rfc/rfc4226.html). `hmac.digest`, de la documentación de [hmac](https://docs.python.org/es/3/library/hmac.html) de Python, y la comprobación de ES384, de la de [cryptography](https://cryptography.io/en/stable/hazmat/primitives/asymmetric/ec/). Los tres solo se enlazan. El laboratorio y los casos son propios.
