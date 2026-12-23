# Avisos para la cuadra

La práctica suma 170 minutos en seis partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 3.

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, el README del laboratorio y las páginas enlazadas. Sirve para buscar cómo se usa algo, no para que te den el resultado. En la parte 6, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

**Elegí una vía** y anotala:

- **Con Python:** en Linux, macOS o Windows, con Python 3.9 o posterior. No se instala nada más.
- **Sin Python:** leés los mismos programas, escribís las mismas predicciones y usás las salidas guardadas del final. Junto a cada resultado anotá «leído», no «ejecutado».

No abras las salidas guardadas antes de escribir tu predicción. Las claves son de prueba y los avisos, inventados. Los programas no usan la red. Solo hace falta para bajar el laboratorio y abrir las páginas de las partes 1 y 2.

**Si algo falla, no sigas con el paso siguiente.** Anotá el comando y el mensaje, y mirá «Si algo falla» en el README. Si a los 15 minutos no sale, usá las salidas guardadas de esa parte.

## 1. Dos casos con respuesta conocida (35 min)

La **terminal** es una ventana donde escribís un comando, apretás Enter y leés la respuesta. En macOS y en Linux se llama Terminal; en Windows, PowerShell.

1. Conseguí el laboratorio: descargá [el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo.
2. Entrá en la carpeta del laboratorio. `cd` cambia de carpeta: escribí `cd`, un espacio y la ruta hasta `tramos/criptografia/labs/04-mac`, o arrastrá la carpeta a la ventana para que la escriba sola. Si la ruta tiene espacios, va entre comillas. `ls` muestra los archivos: tiene que estar `primer_mac.py`.
3. Mirá tu versión con `python3 --version`. En Windows, escribí `py` en lugar de `python3` en todos los comandos.
4. Abrí `primer_mac.py` con un editor de texto y leelo antes de correrlo. Esto es lo que puede ser nuevo:

   | En el programa | Qué hace |
   | --- | --- |
   | `import hmac` | Trae un módulo: funciones que ya vienen con Python, listas para usar |
   | `b"Hi There"` | La `b` pide los bytes del texto. El MAC se calcula con bytes, no con letras |
   | `b"\x0b" * 20` | El byte que en hexadecimal se escribe `0b`, repetido 20 veces |
   | `hmac.digest(clave, mensaje, "sha256")` | Calcula el HMAC-SHA-256: 32 bytes |
   | `.hex()` | Escribe esos bytes como 64 dígitos hexadecimales |
   | `.decode()` | De bytes a texto |

5. Corré `python3 primer_mac.py`. ¿Coincide?
6. Un código propio puede dar siempre lo mismo y estar mal. Por eso se compara con un resultado que publicó otro. Abrí el [§4.3 del RFC 4231](https://www.rfc-editor.org/rfc/rfc4231.html#section-4.3), el caso 2. Un RFC es un documento público con reglas para que los programas se entiendan entre sí.
7. Agregá ese caso en `primer_mac.py`, abajo de la línea que lo dice. El RFC da la clave y el mensaje de dos maneras, en hexadecimal y como texto entre comillas: usá el texto, con la `b` adelante. El mensaje está partido en dos renglones, y el resultado de HMAC-SHA-256 también: unilos. Copiá la forma del caso 1, con sus paréntesis y comas.
8. Corrélo. Tienen que coincidir los dos. Si uno no coincide, buscá la diferencia en lo que copiaste: un espacio cuenta.
9. **La predicción.** Vas a cambiar `Hi There` por `Hi there`, una sola letra. ¿Cuántos dígitos del resultado esperás que cambien: uno, unos pocos o casi todos? Cambialo, corrélo y después dejalo como estaba.

Sin Python: **salidas A**. Escribí el caso 2 en papel.

**Para retomar:** guardá tu predicción y las tres salidas.

## 2. La guía de OWASP (20 min)

Abrí en inglés la [guía de OWASP sobre webhooks](https://cheatsheetseries.owasp.org/cheatsheets/Webhook_Security_Cheat_Sheet.html). Leé «Signature Verification» y «Replay Attack Protection». Acordate de que llama *signature* al MAC, *publisher* a quien manda y *subscriber* a quien recibe.

Contestá con tus palabras:

1. Nombra varias cosas que invalidan el código aunque el aviso diga lo mismo. Anotá tres. ¿Cuál es la del aviso «reescrito» de la primera lectura?
2. La primera oración de «Signature Verification» dice que así el que recibe confirma que el aviso vino de quien corresponde. ¿Qué tiene que ser cierto sobre la clave para que eso valga?
3. ¿Cuánto tiempo pide guardar los números de aviso si el margen es de cinco minutos? ¿Por qué no alcanza con cinco?
4. Cuenta que en GitHub el código cubre solo el cuerpo, y que el identificador del envío viaja en un campo aparte, `X-GitHub-Delivery`. Alguien copió un envío y no tiene la clave. ¿Qué puede cambiar sin que se note?

**Para retomar:** guardá tus cuatro respuestas.

## 3. Cuatro avisos (35 min)

1. Leé `avisos.py`. Son dos funciones: `calcular` y `pasa`. Después leé `cuatro_avisos.py`. `json.loads` convierte un texto JSON en un diccionario, y `json.dumps`, un diccionario en texto. `sys.argv` es la lista de lo que escribiste en la terminal después de `python3`.
2. **La predicción.** Copiá la tabla y completala antes de correr nada. La última columna es sobre lo que **debería** hacer la cuadra:

   | Aviso | Con el MAC, ¿pasa? ¿Por qué? | Con un hash sin clave, ¿pasa? | ¿Hay que hornear? |
   | --- | --- | --- | --- |
   | 1 intacto | | | |
   | 2 alterado, con el código rehecho por quien lo alteró | | | |
   | 3 reescrito con otros espacios | | | |
   | 4 repetido | | | |

3. Corré el programa con el MAC y después con el hash. La segunda es una **demostración insegura**:

   ```sh
   python3 cuatro_avisos.py
   python3 cuatro_avisos.py --hash
   ```

   ¿Qué fila cambió? ¿Qué tenía quien alteró el aviso para lograrlo con el hash, y qué le faltó con el MAC?
4. ¿En qué fila «pasa» y «hay que hornear» no coinciden? ¿Qué dato le falta al aviso para que la cuadra se dé cuenta?
5. Con `--acomodar`, el programa lee el JSON y lo vuelve a escribir **antes** de comprobar. Predecí qué filas cambian y corré `python3 cuatro_avisos.py --acomodar`. Mirá la fila 3: llegó escrita igual que como la deja el programa. Explicá su resultado.
6. Agregá un caso. En `cuatro_avisos.py`, debajo de la lista `casos`, escribí este renglón, con los mismos datos en otro orden. Predecí y corré sin opciones:

   ```python
   casos.append(("5 otro orden", b'{"pan":"figaza","sucursal":"puerto","bandejas":4}', bueno))
   ```
7. Ahora poné un número y una hora adentro. Debajo de lo anterior, escribí estos renglones. El último aviso es una copia a la que alguien sin la clave le cambió el número. Predecí y corré sin opciones:

   ```python
   con_numero = b'{"sucursal":"puerto","numero":101,"hora":1796893200,"pan":"figaza","bandejas":4}'
   su_mac = calcular(CLAVE_COMUN, con_numero)
   casos.append(("6 con numero", con_numero, su_mac))
   casos.append(("7 otro numero", con_numero.replace(b"101", b"102"), su_mac))
   ```

Sin Python: **salidas B**.

**Para retomar:** guardá la tabla con tus predicciones y lo que dio cada aviso.

## 4. ¿Cuál de ellos fue? (20 min)

1. Leé `quien_fue.py`. En todos los renglones, el aviso dice venir del puerto. Cambia quién lo escribe y con qué clave.
2. **La predicción.** Escribí los ocho resultados, cuatro con una sola clave y cuatro con una clave por sucursal. Corré `python3 quien_fue.py` y compará.
3. Tapá la columna «lo escribe» en la primera mitad. Con los resultados solos, ¿podés decir cuál es el renglón del puerto?
4. El puerto dice: «nunca pedí nueve bandejas». Con una clave por sucursal, ¿qué puede afirmar la cuadra para sí misma? ¿Y qué puede demostrarle al dueño de la panadería? ¿Qué está suponiendo en cada caso?
5. Alguien fotografió la clave del puerto. Escribí, en orden, qué hace hoy la cuadra y qué hace el puerto.

Sin Python: **salidas C**.

**Para retomar:** guardá las predicciones y tus respuestas.

## 5. El receptor que recuerda (35 min)

`receptor.py` está empezado. La función `decidir` ya comprueba el MAC y después acepta todo. Faltan tres pasos.

1. Leé `receptor.py`. ¿Por qué `json.loads` está después del paso 1?
2. Corré `python3 check.py`, que le manda quince avisos a tu receptor en orden de llegada. Marca con `REVISAR` los que contesta mal. Con la tercera lectura, explicá por qué falla en cada uno.
3. Escribí los pasos 2, 3 y 4, **de a uno**. Después de cada uno predecí cuántas marcas quedan y corré `python3 check.py`. Lo que necesitás:
   - `ahora` y `aviso["hora"]` son números enteros, en segundos. `abs(x)` da la distancia sin signo: `abs(-3)` y `abs(3)` son 3. Con 300 segundos justos, el aviso todavía vale.
   - Usá `ahora`, no el reloj de tu computadora: el verificador trabaja con horas inventadas.
   - `numero in lista` dice si está, y `lista.append(numero)` lo agrega. La lista ya existe y se llama `aceptados`: agregá ahí, no crees otra.
   - Las respuestas tienen que ser exactamente `"fuera de hora"` y `"repetido"`.

   Si después de alguno la cantidad de marcas no baja, explicá por qué.
4. Cuando diga «Todo coincide», escribí **un aviso que tu receptor acepta y que igual sería un problema**. ¿Qué control haría falta para frenarlo?
5. `aceptados` vive en la memoria del programa. La cuadra acepta el 101 a las 9:00, el programa se reinicia a las 9:02 y a las 9:03 llega una copia exacta. ¿Qué contesta? ¿Y si la copia llega a las 9:10? ¿Qué cambiarías?
6. Otra persona propone mandar `numero` al lado del aviso, sin que lo cubra el MAC, «para no tener que abrir el JSON». Escribí los pasos de alguien que copió un aviso y no tiene la clave.

`bash check.sh` hace lo mismo que `python3 check.py`.

Sin Python: leé `receptor.py` y las **salidas D**. Escribí los tres pasos en papel, seguí con el dedo los seis avisos marcados y decí qué devuelve tu versión en cada uno. Los puntos 4 a 6 se contestan igual.

**Para retomar:** guardá tu `receptor.py`, cuántas marcas quedaban después de cada paso y tus respuestas.

## 6. La balsa de las diez (25 min)

En papel y **sin ayuda**. Caso ficticio.

Una balsa cruza autos por un río. En cada orilla, la norte y la sur, un equipo manda avisos a la cabina con la cantidad de autos que esperan. La cabina suma los avisos que acepta para decidir cuántos viajes hacer. Todo pasa la misma mañana.

| | Constancia |
| --- | --- |
| A | La orilla norte, la orilla sur y la cabina usan la misma clave. El MAC cubre todo el aviso: orilla, número, hora y autos |
| B | A las 10:05 la cabina aceptó `{"orilla":"norte","numero":212,"hora":"10:05","autos":9}`. El MAC pasó. No quedó registrado desde qué equipo llegó |
| C | La cabina rechaza los avisos con más de cinco minutos y los números ya aceptados. Guarda los números en la memoria del programa |
| D | A las 10:19 la cabina aceptó el aviso 87 de la orilla sur, con hora 10:19 y 7 autos. A las 10:20 el programa de la cabina se reinició |
| E | A las 10:22 la cabina aceptó otra vez el aviso 87, con los mismos bytes y el mismo MAC. La suma de la orilla sur quedó en 14 autos |
| F | Entre la orilla sur y la cabina hay un programa que reenvía. Su registro dice: «10:19, aviso 87, sin respuesta. 10:22, aviso 87, reenviado sin cambios» |

Este es el informe que circula:

1. «El aviso 212 lo mandó la orilla norte.»
2. «El aviso 212 lo calculó alguien que tenía la clave.»
3. «El segundo aviso 87 lo fabricó alguien que consiguió la clave.»
4. «El control de los cinco minutos anduvo mal: tendría que haber frenado el segundo 87.»
5. «Con una clave para cada orilla, el segundo 87 no habría pasado.»

Entregá:

- un dictamen de cada punto y con qué constancia: **correcto** si las constancias lo muestran, **equivocado** si alguna lo contradice o si muestran que esa medida no habría evitado lo que pasó, **sin sustento** si ninguna lo muestra ni lo contradice;
- por qué la suma de la orilla sur quedó en 14, en una frase;
- un cambio para que un reinicio no vuelva a causar esto y otro para achicar la lista de quién pudo mandar el 212;
- para el primer cambio, una prueba con un aviso que tiene que pasar y otro que no;
- qué no podés saber con estas constancias.

**Para retomar:** guardá tu dictamen antes de abrir la solución.

## Salidas guardadas para la vía sin Python

Son salidas reales de este laboratorio, corrido por su `probar.sh` el 23 de diciembre de 2026 en Ubuntu 24.04, con Python 3.12.3.

**Salidas A.** `primer_mac.py`, con el caso 2 agregado:

```text
caso 1 Hi There
  dio      b0344c61d8db38535ca8afceaf0bf12b881dc200c9833da726e9376c2e32cff7
  esperado b0344c61d8db38535ca8afceaf0bf12b881dc200c9833da726e9376c2e32cff7
  coincide
caso 2 what do ya want for nothing?
  dio      5bdcc146bf60754e6a042426089575c75a003f089d2739839dec58b964ec3843
  esperado 5bdcc146bf60754e6a042426089575c75a003f089d2739839dec58b964ec3843
  coincide
```

El caso 1 con `Hi there`:

```text
caso 1 Hi there
  dio      b983359eb38e43cf34c69b633fd5d609b2fc3a7e93d9a054d05d1fed76db2894
  esperado b0344c61d8db38535ca8afceaf0bf12b881dc200c9833da726e9376c2e32cff7
  NO COINCIDE
```

**Salidas B.** `cuatro_avisos.py`, primero sin opciones, después con `--hash` y después con `--acomodar`:

```text
1 intacto    PASA     {"sucursal":"puerto","pan":"figaza","bandejas":4}
2 alterado   NO PASA  {"sucursal":"puerto","pan":"figaza","bandejas":40}
3 reescrito  NO PASA  {"sucursal": "puerto", "pan": "figaza", "bandejas": 4}
4 repetido   PASA     {"sucursal":"puerto","pan":"figaza","bandejas":4}
```

```text
1 intacto    PASA     {"sucursal":"puerto","pan":"figaza","bandejas":4}
2 alterado   PASA     {"sucursal":"puerto","pan":"figaza","bandejas":40}
3 reescrito  NO PASA  {"sucursal": "puerto", "pan": "figaza", "bandejas": 4}
4 repetido   PASA     {"sucursal":"puerto","pan":"figaza","bandejas":4}
```

```text
1 intacto    NO PASA  {"sucursal":"puerto","pan":"figaza","bandejas":4}
2 alterado   NO PASA  {"sucursal":"puerto","pan":"figaza","bandejas":40}
3 reescrito  NO PASA  {"sucursal": "puerto", "pan": "figaza", "bandejas": 4}
4 repetido   NO PASA  {"sucursal":"puerto","pan":"figaza","bandejas":4}
```

El renglón que agrega el punto 6:

```text
5 otro orden NO PASA  {"pan":"figaza","sucursal":"puerto","bandejas":4}
```

Los dos que agrega el punto 7:

```text
6 con numero PASA     {"sucursal":"puerto","numero":101,"hora":1796893200,"pan":"figaza","bandejas":4}
7 otro numero NO PASA  {"sucursal":"puerto","numero":102,"hora":1796893200,"pan":"figaza","bandejas":4}
```

**Salidas C.** `quien_fue.py`:

```text
Una sola clave para las dos sucursales y la cuadra
  lo escribe puerto       PASA
  lo escribe centro       PASA
  lo escribe la cuadra    PASA
  lo escribe alguien más  NO PASA
Una clave para cada sucursal. La cuadra tiene las dos
  lo escribe puerto       PASA
  lo escribe centro       NO PASA
  lo escribe la cuadra    PASA
  lo escribe alguien más  NO PASA
```

**Salidas D.** `check.py`, con `receptor.py` como se entrega:

```text
bien     el 101, nuevo
REVISAR  el mismo 101, copiado, un minuto después. Tu receptor devolvió: acepta
bien     un aviso alterado que dice ser el 102
bien     el 102 verdadero
REVISAR  un reintento del 102, con hora nueva. Tu receptor devolvió: acepta
bien     el 104, que llegó antes que el 103
bien     el 103, que llegó después
REVISAR  el 105, demorado 301 segundos. Tu receptor devolvió: acepta
bien     un reintento del 105, con hora nueva
bien     el 106, demorado 300 segundos justos
REVISAR  el 107, con la hora adelantada 301 segundos. Tu receptor devolvió: acepta
bien     el 108, con la hora adelantada 300 segundos
bien     el 109, con el JSON reescrito con otros espacios
REVISAR  el mismo 101 del principio, una hora después. Tu receptor devolvió: acepta
REVISAR  un reintento del 101, una hora después, con hora nueva. Tu receptor devolvió: acepta
Casos para revisar: 6 de 15
```

> **Fuente:** la lectura de la parte 2 es [Webhook Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Webhook_Security_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Las claves, los mensajes y los resultados de los dos casos de la parte 1 son del [RFC 4231](https://www.rfc-editor.org/rfc/rfc4231.html), §§4.2 y 4.3. Las funciones son de la documentación de [hmac](https://docs.python.org/es/3/library/hmac.html), de Python. Los dos últimos solo se enlazan. El laboratorio y los casos son propios.
