# El inventario y las fichas

La práctica suma 185 minutos en seis partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 3: ahí termina el inventario y empieza el programa.

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, el README del laboratorio y las páginas enlazadas. Sirve para buscar cómo se usa algo, no para que te den el resultado. En la parte 6, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

**Elegí una vía** para las partes 4 y 5, y anotala:

- **Con Python:** en Linux, macOS o Windows, con Python 3.9.2 o posterior.
- **Sin instalar nada:** leés los mismos programas, escribís las mismas predicciones y usás las salidas guardadas del final. Junto a cada resultado anotá «leído», no «ejecutado».

No abras las salidas guardadas antes de escribir tu predicción.

## 1. ¿Cambiaron las fechas? (35 min)

Cuatro palabras para leer en inglés: *deprecated* es desaconsejado; *disallowed*, prohibido; *key establishment*, acordar claves; *downgrade attack*, ataque de degradación.

1. **Empezá por lo que pudo cambiar.** Leé el [comunicado del NIST del 3 de diciembre de 2026](https://www.nist.gov/pqc/nist-statement-implications-recent-research-cryptographic-security), que ocupa media página. ¿Qué dos cosas pide? ¿Qué anuncia? ¿Da alguna fecha?
2. Abrí las [novedades del proyecto poscuántico del NIST](https://csrc.nist.gov/projects/post-quantum-cryptography/news) y buscá si hay un calendario posterior a ese día. El 23 de diciembre de 2026, lo último sobre el calendario era el IR 8547, del 27 de octubre. Anotá la fecha en que miraste y qué encontraste.

   Si hay uno nuevo, usalo: escribí las fechas nuevas y, en la regla, cambiá 2030 por el primer año que desaconseje. Si cambia según el algoritmo, usá en cada renglón el año del suyo. La solución usa 2030; donde no coincida, explicá por qué. Si la página no abre, anotalo y seguí con 2030.
3. Abrí el [IR 8547](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf). Leé las cuatro definiciones de la página 14 (21 en el visor de PDF) y las tablas 2 y 4 con el texto que las rodea, páginas 15 a 17 (22 a 24 en el visor). Contestá:
   - ¿Quién decide si se sigue usando un algoritmo desaconsejado?
   - P-384 y RSA de 4096 bits son más grandes que P-256 y RSA de 2048. ¿Tienen otras fechas? Buscá la columna *Parameters*.
   - ¿Hay sistemas con plazos anteriores a los de las tablas? ¿Cuáles?
   - ¿Aparece AES en la tabla 2 o en la 4?
4. Abrí el [CSWP 39 del NIST](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.39-upd1.pdf) y leé los dos primeros párrafos del §3.2.3, páginas 11 y 12 (16 y 17 en el visor). *Cipher suite* es el conjunto de algoritmos que se elige para una conexión. ¿Qué hay que proteger además de los datos? ¿Qué logra quien ataca si no se protege?

**Para retomar:** guardá las respuestas y la fecha en que miraste.

## 2. El inventario (40 min)

**Caso ficticio.** Hoy es 23 de diciembre de 2026. Además del archivo de coordenadas, que ya viste resuelto, el equipo juntó estos usos. Delfina cuida los datos; Ramiro, el campamento; Ona, el sitio web. La campaña sale en febrero.

| | Qué es | Qué se sabe |
| --- | --- | --- |
| A | Conexión del campamento con la base | Cada noche manda las coordenadas del día. La clave se acuerda con X25519 y los datos van con AES-256-GCM. La atiende Ramiro |
| B | Disco de respaldo | Las coordenadas, cifradas con AES-256-GCM. La clave está en un papel, en la caja fuerte de la base, y nunca viaja. Lo cuida Delfina |
| C | Fichas de los hallazgos | Se firman con Ed25519 y son públicas. Dentro de veinte años alguien va a querer comprobarlas. Son de Delfina |
| D | Reservas de visitas, en el sitio web | La clave se acuerda con `X25519MLKEM768`. Las reservas se borran a los 30 días. Es de Ona |
| E | Actualizaciones del programa de las tablets | Se firman con ECDSA P-256. La clave para comprobarlas está grabada en cada tablet y solo se cambia con un cable, en la base. Las cuida Ramiro |
| F | Mensajes de logística | Turnos y compras. La clave se acuerda con ECDH P-256. Dejan de importar cuando termina la campaña, en abril de 2027. Son de Ramiro |
| G | Estación de humedad | Cada aviso lleva un HMAC-MD5. Es un equipo viejo, y no van a comprar otro igual. La mira Ramiro |
| H | Escaneos en 3D | Al lado de cada uno se guarda su SHA-256, para notar si se dañó al copiarlo. Son de Delfina |
| I | Tablet de fotos | «Cifra las fotos, que muestran el lugar exacto de cada hallazgo, antes de mandarlas.» Nadie sabe con qué. La usa Ramiro |

1. Aplicá la regla de la lectura 1 a cada renglón. Escribí la **decisión** (reemplazar ya, planificar, dejar anotado o averiguar) y **el dato que la decide**.
2. A lo que se reemplaza o se planifica, ponele una **fecha** y un **responsable**. Elegís vos la fecha; explicá de qué depende.
3. Hay dos renglones que usan AES-256 con las mismas coordenadas y no terminan igual. ¿Cuáles son y qué los separa?
4. Para lo que se reemplaza ya, escribí qué **no** arregla el cambio.
5. Para lo que se deja anotado, escribí cuándo lo volverías a mirar.

**Para retomar:** guardá tu tabla.

## 3. Quién lo dice (25 min)

1. Leé estas cuatro partes y nada más:
   - la acción 1 del [aviso de la NSA](https://www.aha.org/system/files/media/file/2026/12/national-security-agency-cybersecurity-advisory-immediate-actions-to-push-toward-post-quantum-december-2026.pdf), en la página 1: es una copia que publica una asociación de hospitales;
   - los tres puntos del resumen, al comienzo de [What to Make of the NSA Advisory](https://words.filippo.io/nsa-advisory/), de Filippo Valsorda;
   - los tres primeros párrafos de «Stage 2» en la [guía poscuántica de OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Post_Quantum_Cryptography_Cheat_Sheet.html);
   - la [declaración conjunta de Anthropic y OpenAI](https://www.anthropic.com/news/joint-statement-cryptography), del 5 de diciembre.
2. Clasificá cada frase según lo que hace la fuente que nombra: la **afirma**, la **deduce**, la **recomienda** o **no la dice**. Copiá las palabras en inglés que lo muestran.
   1. «El NIST va a publicar un calendario más exigente», según el NIST.
   2. «La curva P-256 está rota», según la NSA.
   3. «Las curvas elípticas de 256 bits están rotas o son bastante más débiles de lo que se creía», según Valsorda.
   4. «Hay que retirar P-256 ya», según OWASP.
   5. «Encontramos debilidades en parte de la criptografía que protege internet», según Anthropic y OpenAI.
   6. «La debilidad está en las curvas elípticas de 256 bits», según Anthropic y OpenAI.
3. Volvé a tu inventario. En los renglones que usan P-256, Ed25519 o X25519 solo, agregá **quién pide un plazo más corto** y **a quién obliga**. ¿Adelantarías alguna fecha?
4. Escribí dos frases para el equipo sobre P-256: una con lo que se sabe y otra con lo que no. Que no asusten ni tranquilicen de más.

**Acá termina la primera parte. Para retomar:** guardá el inventario completo y las dos frases.

## 4. Quien recibe decide (30 min)

Llegó el turno del renglón C. El equipo ya eligió la versión 2 del formato de las fichas, que firma con ML-DSA-65.

1. Conseguí el laboratorio: descargá [el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo. Abrí la **terminal**, la ventana donde se escriben comandos (en Windows, PowerShell), y entrá en la carpeta: escribí `cd`, un espacio y la ruta hasta `tramos/criptografia/labs/14-algoritmos-que-envejecen`.
2. Creá un **entorno virtual**, una carpeta con su propio Python, activalo e instalá ahí la biblioteca. Un comando por renglón. En Linux y macOS:

   ```sh
   python3 -m venv trabajo/entorno
   source trabajo/entorno/bin/activate
   python -m pip install --only-binary=:all: "cryptography>=48.0.1"
   ```

   En Windows:

   ```powershell
   py -m venv trabajo\entorno
   trabajo\entorno\Scripts\Activate.ps1
   python -m pip install --only-binary=:all: "cryptography>=48.0.1"
   ```

   Si algo falla, mirá «Si algo falla» en el README del laboratorio. Si no sale en 10 minutos, pasá a la vía sin instalar.
3. Corré `python crear_fichas.py`. Crea las claves de prueba y cinco fichas en la versión 1. Son archivos **JSON**: texto con nombres y valores, como un diccionario. Abrí una con un editor de texto, en `trabajo/archivo-v1`, y buscá los tres datos que trae.
4. Abrí `recibir.py` y leelo. Esto es lo que puede ser nuevo:

   | En el programa | Qué hace |
   | --- | --- |
   | `from formato import …` | Trae funciones que están en `formato.py`, en la misma carpeta |
   | `{1, 2}` | Un **conjunto**: valores sin orden y sin repetir |
   | `3 in {1, 2}` y `3 not in {1, 2}` | Preguntan si el 3 está o no está: `False` y `True` |
   | `firma_pasa(ficha, publicas)` | Comprueba la firma con el algoritmo de la versión que dice la ficha |
   | `dict(falsa, version=2)` | Una copia de la ficha, con la versión cambiada |

   La ficha 3 es una **demostración insegura**: se hace de cuenta que alguien ajeno ya sabe fabricar firmas de la versión 1, y para mostrarlo se usa la clave de prueba.
5. **La predicción.** A `recibir` le falta un paso: hoy comprueba la firma y nada más. Para cada uno de los seis mensajes escribí si lo acepta. Corré `python recibir.py` y compará.
6. Predecí qué cambia si solo se permite la versión 2, con el programa tal como está. Corré `python recibir.py --solo-2`. ¿Por qué da eso?
7. Escribí el paso 1 en `recibir.py`. Son dos renglones. Predecí los seis resultados con las dos listas y corré los dos comandos.
8. Los mensajes 2 y 3 reciben siempre la misma respuesta. ¿Podría el programa aceptar uno y rechazar el otro mirando solo la firma? ¿Qué se pierde el día que se saca la versión 1, y qué hay que hacer antes?

Sin instalar: **salidas A**. Escribí el paso 1 en papel y seguí con el dedo qué devuelve en cada mensaje.

**Para retomar:** guardá `recibir.py` y tus respuestas. Cada vez que abras una terminal nueva, repetí el `cd` y el comando que activa el entorno.

## 5. Pasar el archivo viejo (25 min)

1. Leé `convertir.py`. Lee cada ficha de `trabajo/archivo-v1`, la pasa por la función `convertir` y guarda el resultado en `trabajo/archivo-v2`. No toca las originales. `None` es el valor que usa Python para decir «nada».
2. **La predicción.** Una de las cinco fichas fue cambiada después de la firma. Con el programa tal como está, ¿qué va a decir la versión 1 de esa ficha? ¿Y la versión 2? Corré `python convertir.py`.
3. Explicá qué pasó con esa ficha. ¿Qué vería alguien que mira solo el archivo nuevo?
4. Escribí el paso 1 de `convertir`. Predecí y volvé a correrlo.
5. Corré `python check.py`, que prueba tus dos programas con fichas nuevas. Tiene que terminar en «Todo coincide». Si marca un caso con `REVISAR`, leé cuál es, explicá por qué tu programa contesta eso y corregilo.
6. ¿Qué harías con la ficha que no se convirtió?
7. El programa confía en que una firma de la versión 1 que pasa es buena. ¿Hasta cuándo se puede hacer esta conversión? Si se hiciera después, ¿qué otra prueba haría falta?

`bash check.sh` hace lo mismo que `python check.py`.

Sin instalar: **salidas B**. Escribí el paso 1 en papel; los puntos 3, 6 y 7 se contestan igual.

**Para retomar:** guardá `convertir.py` y tus respuestas. Al terminar la clase, borrá la carpeta `trabajo`: tiene las claves de prueba y el entorno virtual.

## 6. Las fórmulas de la perfumería (30 min)

En papel y **sin ayuda**. Caso ficticio. Hoy es 23 de diciembre de 2026.

Una perfumería artesanal de Mendoza le manda sus fórmulas a un laboratorio que hace las mezclas. Violeta maneja los sistemas. Ninguna ley ni contrato les exige seguir normas de Estados Unidos.

| | Constancia |
| --- | --- |
| A | Las fórmulas tienen que seguir secretas al menos hasta 2040. Cada archivo va cifrado con AES-256-GCM. En la **versión 1**, su clave viaja al lado, cifrada con RSA de 4096 bits |
| B | En la **versión 2**, la clave de cada archivo se protege con ML-KEM-768 combinado con X25519. Los datos siguen con AES-256-GCM |
| C | El 1 de diciembre Violeta actualizó el programa en la computadora de la oficina. En la notebook del taller no se instaló: el registro del 20 de diciembre dice «versión 1» |
| D | El registro del laboratorio, del 1 al 20 de diciembre: 14 fórmulas en versión 2 y 3 en versión 1. Aceptó las 17. Las tres salieron de la notebook del taller |
| E | En el programa del laboratorio, las versiones permitidas son `{1, 2}` |
| F | Los pedidos de frascos no son secretos. Van firmados con ECDSA P-256, y cada uno se comprueba el día que llega |
| G | Los sensores de temperatura del depósito son viejos. Protegen sus avisos con HMAC-MD5 |

Este es el informe que circula:

1. «RSA de 4096 bits es el doble que el habitual: por eso, según la regla, las fórmulas de la versión 1 pueden esperar.»
2. «Desde el 1 de diciembre, todas las fórmulas viajan en la versión 2.»
3. «Alguien guardó una copia de las tres fórmulas que salieron en la versión 1.»
4. «Si el laboratorio saca el 1 de su lista, la próxima fórmula que mande la notebook ya no va a viajar protegida con RSA.»
5. «Según la regla, los avisos de los sensores se dejan anotados.»
6. «El NIST obliga a la perfumería a dejar P-256 en los pedidos después de 2035.»

Entregá:

- un dictamen de cada punto y con qué constancia: **correcto** si las constancias o la regla lo sostienen, **equivocado** si lo contradicen, **sin sustento** si nada lo muestra ni lo contradice;
- lo primero que hay que cambiar, dónde y por qué ahí;
- el orden de los pasos hasta que la versión 1 quede cerrada;
- qué comprobarías para saber que quedó cerrada, con un caso que tiene que pasar y otro que no;
- qué no podés saber con estas constancias.

**Para retomar:** guardá tu dictamen antes de abrir la solución.

## Salidas guardadas para la vía sin instalar

Son salidas reales de este laboratorio, corrido por su `probar.sh` el 23 de diciembre de 2026 en Ubuntu 24.04, con Python 3.12.3 y cryptography 51.0.1.

**Salidas A.** `recibir.py` como se entrega. Primero sin opciones y después con `--solo-2`:

```text
Versiones permitidas: [1, 2]
1 nueva, en versión 2                acepta
2 de la tablet vieja, en versión 1   acepta
3 falsa, en versión 1                acepta
4 la falsa, marcada como versión 2   firma
5 la nueva, marcada como versión 1   firma
6 la nueva, marcada como versión 3   firma
```

```text
Versiones permitidas: [2]
1 nueva, en versión 2                acepta
2 de la tablet vieja, en versión 1   acepta
3 falsa, en versión 1                acepta
4 la falsa, marcada como versión 2   firma
5 la nueva, marcada como versión 1   firma
6 la nueva, marcada como versión 3   firma
```

Con el paso 1 escrito, en el mismo orden:

```text
Versiones permitidas: [1, 2]
1 nueva, en versión 2                acepta
2 de la tablet vieja, en versión 1   acepta
3 falsa, en versión 1                acepta
4 la falsa, marcada como versión 2   firma
5 la nueva, marcada como versión 1   firma
6 la nueva, marcada como versión 3   version
```

```text
Versiones permitidas: [2]
1 nueva, en versión 2                acepta
2 de la tablet vieja, en versión 1   version
3 falsa, en versión 1                version
4 la falsa, marcada como versión 2   firma
5 la nueva, marcada como versión 1   version
6 la nueva, marcada como versión 3   version
```

**Salidas B.** `convertir.py` como se entrega y, después, con el paso 1 escrito:

```text
ficha-1.json  versión 1: PASA     versión 2: PASA
ficha-2.json  versión 1: PASA     versión 2: PASA
ficha-3.json  versión 1: PASA     versión 2: PASA
ficha-4.json  versión 1: NO PASA  versión 2: PASA
ficha-5.json  versión 1: PASA     versión 2: PASA
```

```text
ficha-1.json  versión 1: PASA     versión 2: PASA
ficha-2.json  versión 1: PASA     versión 2: PASA
ficha-3.json  versión 1: PASA     versión 2: PASA
ficha-4.json  versión 1: NO PASA  no se convirtió
ficha-5.json  versión 1: PASA     versión 2: PASA
```

> **Fuente:** las lecturas de la parte 1 son el [comunicado del 3 de diciembre](https://www.nist.gov/pqc/nist-statement-implications-recent-research-cryptographic-security), el [IR 8547](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf) y el [CSWP 39-upd1](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.39-upd1.pdf), del NIST, dominio público en Estados Unidos. Las de la parte 3 son el aviso PP-26-4956 de la NSA, dominio público en Estados Unidos; [What to Make of the NSA Advisory](https://words.filippo.io/nsa-advisory/), de Filippo Valsorda, y la [declaración conjunta](https://www.anthropic.com/news/joint-statement-cryptography) de Anthropic y OpenAI, que solo se enlazan; y [Post-Quantum Cryptography](https://cheatsheetseries.owasp.org/cheatsheets/Post_Quantum_Cryptography_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Ed25519 y ML-DSA se usan con la biblioteca [cryptography](https://cryptography.io/en/stable/hazmat/primitives/asymmetric/mldsa/). El inventario, el formato de las fichas y los casos son propios.
