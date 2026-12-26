# Seis mensajes para un agente

Lo esencial de la práctica son las partes 1, 3, 4, 5 y 6, y suma 160 minutos. La parte 2 es **optativa** y agrega 25. Lo demás de la clase se hace entero sin ella. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 3.

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, el README del laboratorio y las páginas enlazadas. Sirve para buscar cómo se usa algo, no para que te den el resultado. En la parte 6, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

**Elegí una vía** y anotala:

- **Con Python:** en Linux, macOS o Windows, con Python 3.9.2 o posterior. Hacés todo.
- **Sin instalar nada:** leés los mismos programas, escribís las mismas predicciones y usás las salidas guardadas del final. Junto a cada resultado anotá «leído», no «ejecutado».

No abras las salidas guardadas antes de escribir tu predicción. Las claves son de prueba y las órdenes, inventadas: nada de esto se conecta con una compuerta.

## 1. Instalar y hacer una firma (40 min)

La **terminal** es una ventana donde escribís un comando, apretás Enter y leés la respuesta. En macOS y en Linux se llama Terminal; en Windows, PowerShell.

1. Conseguí el laboratorio: descargá [el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo.
2. Abrí la terminal y entrá en la carpeta del laboratorio. `cd` cambia de carpeta. Escribí `cd`, un espacio y la ruta hasta `tramos/criptografia/labs/11-firmas`, o arrastrá la carpeta a la ventana para que la escriba sola. Si la ruta tiene espacios, va entre comillas. Para confirmar, `ls` muestra los archivos: tiene que estar `primera_firma.py`.
3. Creá un **entorno virtual**: una carpeta con su propio Python, donde se instalan bibliotecas sin tocar el resto de la computadora. Después **activalo**, para que `python` sea el de esa carpeta. Va un comando por renglón.

   En Linux y macOS:

   ```sh
   python3 -m venv trabajo/entorno
   source trabajo/entorno/bin/activate
   ```

   En Windows:

   ```powershell
   py -m venv trabajo\entorno
   trabajo\entorno\Scripts\Activate.ps1
   ```

4. Instalá la biblioteca. `pip` es el programa que las descarga; `--only-binary=:all:` le pide una versión ya preparada, para no tener que compilar nada:

   ```sh
   python -m pip install --only-binary=:all: "cryptography>=48.0.1"
   ```

   Si algo falla acá, mirá «Si algo falla» en el README del laboratorio. Si no sale en 15 minutos, pasá a la vía sin instalar: aprendés lo mismo.
5. Abrí `primera_firma.py` con un editor de texto y leelo antes de correrlo. Esto es lo que puede ser nuevo:

   | En el programa | Qué hace |
   | --- | --- |
   | `from … import …` | Trae una herramienta que escribió otra persona, de una biblioteca |
   | `b"Abrir…"` | La `b` pide los bytes del texto, que es lo que se firma |
   | `.decode()` | El camino inverso: de bytes a texto |
   | `privada.sign(orden)` | Firma |
   | `publica.verify(firma, texto)` | Comprueba. Si no pasa, no devuelve `False`: lanza una **excepción** |
   | `try:` … `except InvalidSignature:` | Intenta lo primero; si aparece esa excepción, hace lo segundo en lugar de cortar el programa |

   Una excepción es la manera en que Python avisa que algo no salió. Si nadie la atiende, el programa se corta. Acá eso ayuda: quien se olvida de mirar el resultado no sigue de largo.
6. **La predicción.** El programa comprueba tres veces e imprime si dos firmas de la misma orden son iguales. Escribí las cuatro respuestas.
7. Correlo con `python primera_firma.py` y compará.
8. En el renglón que prueba la orden de 90 minutos, reemplazá ese texto por `Abrir la Compuerta 3 durante 40 minutos`. Es igual a la orden firmada, salvo una mayúscula. Predecí y corré otra vez.

Sin instalar: **salidas A**.

**Para retomar:** guardá tus predicciones y la salida. Cada vez que abras una terminal nueva, repetí el `cd` y el comando que activa el entorno.

## 2. Optativa: dos lecturas en inglés (25 min)

**Esta parte es optativa.** Si la salteás, no clasificás un registro con la tabla de OWASP. Qué afirma una firma y qué no ya está en la primera lectura: pasá a la parte 3.

1. Abrí la [SP 800-175B del NIST](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-175Br1.pdf) y leé el §4.2.3, páginas 36 a 38 (44 a 46 en el visor de PDF). Contestá:
   - ¿Qué tiene que seguir secreto para que todo lo demás valga?
   - La figura 4 muestra que se comprueba la firma con los datos **recibidos**, a los que llama M2, y no M1. ¿Por qué usa dos nombres?
   - El último párrafo dice que muchas veces importa saber cuándo se firmó. ¿La firma sola lo dice?
   - La lista de algoritmos no nombra ML-DSA. Mirá la fecha del documento en su portada. ML-DSA se normalizó en agosto de 2024.
2. Abrí la guía de OWASP [Verifying Third-Party Agent Execution Evidence](https://cheatsheetseries.owasp.org/cheatsheets/Verifying_Third_Party_Agent_Execution_Evidence_Cheat_Sheet.html). Leé la introducción, con su tabla de tres resultados, y la pregunta 1, «Who could have written or altered it?».
3. Aplicala. **Caso ficticio.** `riego-norte` lo maneja una empresa contratada. El agente firma un registro: «abrí la compuerta 3 a las 10:05». El consorcio tiene un medidor de caudal propio, que el agente no puede tocar y que anotó más agua desde las 10:06. Clasificá cada uno con la tabla de OWASP:
   - «La clave del agente firmó ese registro», comprobado con una clave pública que el consorcio obtuvo por su cuenta.
   - «La compuerta se abrió», si solo tenés el registro.
   - «A las 10:06 empezó a pasar más agua por el medidor.»
   - «El agente no abrió ninguna otra compuerta.» No hay medidores en las demás, y el registro no nombra ninguna otra.

**Para retomar:** guardá tus respuestas.

## 3. Seis casos (30 min)

1. Corré `python claves.py`. Crea tres pares de claves en `trabajo/claves/`: `irene`, `bruno` y `ajena`. Las privadas quedan en una carpeta y la lista del agente, en otra. ¿Qué nombre falta en la lista?
2. Leé `seis_casos.py`, hasta donde arma la lista `casos`. Usa funciones de `firmas.py`; abrilo si querés ver qué hacen. `json.dumps` convierte un diccionario en texto, y `dict(intacta, texto=…)` hace una copia de un diccionario con un valor cambiado.
3. **La predicción.** Copiá la tabla y completala antes de correr nada. La tercera columna es sobre lo que **debería** hacer un buen agente, que ya cumplió la orden 41 una vez, cuando llegó el mensaje 1:

   | Mensaje | ¿Pasa la firma con la lista? ¿Por qué? | ¿Hay que cumplirlo? |
   | --- | --- | --- |
   | 1 intacta | | |
   | 2 alterada | | |
   | 3 otra clave | | |
   | 4 clave adjunta | | |
   | 5 otro uso | | |
   | 6 repetida | | |

4. Corré `python seis_casos.py` y compará. ¿En qué fila no coinciden la segunda y la tercera columna?
5. **Una demostración insegura.** Con `--usar-adjunta`, el programa comprueba con la clave que trae el mensaje, si trae una. Predecí qué fila cambia y corré:

   ```sh
   python seis_casos.py --usar-adjunta
   ```

   Los mensajes 3 y 4 llevan la misma firma. ¿Por qué ahora dan distinto? ¿Quién eligió la clave en cada caso?
6. Irene deja el consorcio. Predecí qué cambia si se la saca de la lista y corré `python seis_casos.py --sin-irene`. ¿Hizo falta que ella devolviera algo?
7. Agregá un caso. En `seis_casos.py`, debajo de la lista `casos`, escribí este renglón, que saca un espacio del texto y nada más. Predecí y corré:

   ```python
   casos.append(("7 un espacio", dict(intacta, texto=texto.replace(": 41", ":41"))))
   ```

Sin instalar: **salidas B**.

**Para retomar:** guardá la tabla con tus predicciones y lo que dio cada mensaje.

## 4. ¿Quien comprueba puede fabricar? (15 min)

1. Leé `mac_o_firma.py`. En la primera mitad la oficina y el agente comparten un secreto; en la segunda, el agente tiene solo la clave pública. `hasattr(cosa, "sign")` pregunta si esa cosa sabe hacer `sign`.
2. **La predicción.** El agente inventa «Abrir todas las compuertas». ¿Pasa con el MAC? ¿Y con la firma? Corré `python mac_o_firma.py`.
3. Irene dice: «yo nunca mandé esa orden». ¿Qué puede mostrar el agente si la orden llegó con un MAC? ¿Y si llegó firmada? En el segundo caso, ¿qué explicación posible queda abierta?

Sin instalar: **salidas C**.

**Para retomar:** guardá tus tres respuestas.

## 5. Completar el agente (45 min)

`agente.py` está empezado. La función `decidir` ya comprueba la firma y después acepta todo. Faltan tres pasos.

1. Corré `python check.py`, que le manda once órdenes a tu agente. Marca con `REVISAR` las que contesta mal. Con la lectura 3, explicá por qué falla en cada una.
2. Escribí los pasos 2, 3 y 4, **de a uno**. Después de cada uno predecí cuántas marcas quedan y corré `python check.py`. Lo que necesitás:
   - `orden` es un diccionario: `orden["para"]` da el destinatario.
   - Las horas están escritas como `2026-12-10 09:30`, siempre con el mismo largo. Por eso se pueden comparar como texto con `<` y `>`: el orden alfabético es también el orden en el tiempo. La orden vale hasta el minuto de `vence` inclusive.
   - `numero in lista` dice si está, y `lista.append(numero)` lo agrega.
   - Las respuestas tienen que ser exactamente `"destino"`, `"vencida"` y `"repetida"`.
3. Cuando diga «Todo coincide», escribí **un caso que tu agente acepta y que igual sería un problema**. ¿Qué dato o qué control haría falta para frenarlo?
4. `usadas` vive en la memoria del programa. ¿Qué órdenes volverían a pasar si el agente se reinicia? ¿Hasta cuándo?

`bash check.sh` hace lo mismo que `python check.py`.

Sin instalar: leé `agente.py` y las **salidas D**. Escribí los tres pasos en papel, seguí con el dedo las cuatro órdenes marcadas y decí qué devuelve tu versión en cada una. Los puntos 3 y 4 se contestan igual.

**Para retomar:** guardá tu `agente.py` y las dos respuestas. Al terminar la clase, borrá la carpeta `trabajo`: tiene las claves de prueba y el entorno virtual.

## 6. Las partituras del sábado (30 min)

En papel y **sin ayuda**. Caso ficticio.

Una orquesta de aficionados tiene un agente que imprime las partituras y las reparte. Renata, que cuida el archivo de música, revisa cada obra y firma una aprobación. Todas las horas son de noviembre de 2026.

| | Constancia |
| --- | --- |
| A | La aprobación dice: `{"aprobacion": 18, "para": "impresor", "archivo": "obertura.pdf", "copias": 60, "vence": "2026-11-20 18:00"}` |
| B | La firma de la aprobación pasa con la clave de `renata` en la lista del agente, para el uso «aprobaciones». La lista la guarda la directora en otro equipo, y no cambia desde marzo |
| C | Renata revisó `obertura.pdf` y firmó el martes 17 a las 10:00. Guardó una copia de lo que revisó |
| D | `obertura.pdf` está en una carpeta donde pueden escribir los cuatro arregladores. Alguien lo reemplazó el miércoles 18 a las 21:10. No quedó anotado quién |
| E | El agente imprimió las 60 copias el jueves 19 a las 9:00. Es la primera y única vez que usó la aprobación 18 |
| F | Las copias tienen doce compases que no están en la copia que guardó Renata |

Este es el informe que circula:

1. «Alguien más tiene la clave privada de Renata.»
2. «La comprobación de la firma anduvo mal: tendría que haber notado el cambio.»
3. «Lo que se imprimió no es lo que Renata revisó.»
4. «Renata aprobó los doce compases, porque la aprobación seguía vigente el jueves.»
5. «Si las aprobaciones vencen en una hora, el problema queda resuelto.»

Entregá:

- un dictamen de cada punto y con qué constancia: **correcto** si las constancias lo muestran, **equivocado** si alguna lo contradice, **sin sustento** si ninguna lo muestra ni lo contradice;
- la causa, en una frase;
- un cambio en lo que firma Renata y otro en lo que hace el agente, para que esto se note;
- qué comprobarías para saber que el arreglo funciona, con un caso que tiene que pasar y otro que no;
- qué no podés saber con estas constancias.

**Para retomar:** guardá tu dictamen antes de abrir la solución.

## Salidas guardadas para la vía sin instalar

Son salidas reales de este laboratorio, corrido por su `probar.sh` el 23 de diciembre de 2026 en Ubuntu 24.04, con Python 3.12.3 y cryptography 51.0.1.

**Salidas A.** `primera_firma.py`, como se entrega:

```text
La orden mide 39 bytes. La firma mide 3309
PASA     Abrir la compuerta 3 durante 40 minutos
NO PASA  Abrir la compuerta 3 durante 90 minutos
Firmo otra vez la misma orden. Las dos firmas son iguales: False
PASA     Abrir la compuerta 3 durante 40 minutos
```

Con el cambio del punto 8, la tercera línea:

```text
NO PASA  Abrir la Compuerta 3 durante 40 minutos
```

**Salidas B.** `seis_casos.py`, sin la primera línea, que muestra el texto firmado. Primero con la lista, después con `--usar-adjunta` y después con `--sin-irene`:

```text
1 intacta        la firma PASA
2 alterada       la firma NO PASA
3 otra clave     la firma NO PASA
4 clave adjunta  la firma NO PASA
5 otro uso       la firma NO PASA
6 repetida       la firma PASA
```

```text
1 intacta        la firma PASA
2 alterada       la firma NO PASA
3 otra clave     la firma NO PASA
4 clave adjunta  la firma PASA
5 otro uso       la firma NO PASA
6 repetida       la firma PASA
```

```text
1 intacta        la firma NO PASA
2 alterada       la firma NO PASA
3 otra clave     la firma NO PASA
4 clave adjunta  la firma NO PASA
5 otro uso       la firma NO PASA
6 repetida       la firma NO PASA
```

Con el renglón del punto 7, al final de la primera:

```text
7 un espacio     la firma NO PASA
```

**Salidas C.** `mac_o_firma.py`:

```text
Con un MAC
  el agente inventa una orden y le calcula el MAC: PASA
Con una firma
  la clave pública sabe comprobar: True
  la clave pública sabe firmar: False
  el agente inventa una orden y la firma con una clave propia: NO PASA
```

**Salidas D.** `check.py`, con `agente.py` como se entrega:

```text
bien     una orden nueva de Irene
REVISAR  la misma orden, que Irene firmó otra vez. Tu agente devolvió: acepta
bien     una orden inventada, con una clave que no está en la lista
bien     la orden verdadera que lleva ese mismo número
bien     una orden de Bruno
bien     una orden de Bruno que dice ser de Irene
REVISAR  una orden para otro agente. Tu agente devolvió: acepta
bien     un simulacro
REVISAR  una orden vencida hace una hora. Tu agente devolvió: acepta
REVISAR  una orden vencida ayer, a la tarde. Tu agente devolvió: acepta
bien     una orden que vence mañana a la mañana
Casos para revisar: 4 de 11
```

> **Fuente:** las dos lecturas optativas de la parte 2 son la [SP 800-175B Rev. 1](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-175Br1.pdf), de Elaine Barker, NIST, dominio público en Estados Unidos, y [Verifying Third-Party Agent Execution Evidence](https://cheatsheetseries.owasp.org/cheatsheets/Verifying_Third_Party_Agent_Execution_Evidence_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). La fecha de ML-DSA, del [FIPS 204](https://nvlpubs.nist.gov/nistpubs/fips/nist.fips.204.pdf). `sign`, `verify` y el contexto, de la documentación de [cryptography](https://cryptography.io/en/stable/hazmat/primitives/asymmetric/mldsa/). El entorno virtual, de la documentación de [venv](https://docs.python.org/es/3/library/venv.html), y el MAC, de la de [hmac](https://docs.python.org/es/3/library/hmac.html), las dos de Python. Las tres últimas solo se enlazan. El laboratorio y los casos son propios.
