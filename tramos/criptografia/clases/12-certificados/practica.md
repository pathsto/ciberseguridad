# Una cadena propia, y cómo se corta

Lo esencial de la práctica son las partes 1, 3, 4 y 6, y suma 145 minutos. Las partes 2 y 5 son **optativas** y agregan 50. Lo demás de la clase se hace entero sin ellas. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 3.

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, el README del laboratorio y las páginas enlazadas. Sirve para buscar cómo se usa algo, no para que te den el resultado. En la parte 6, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

**Elegí una vía** y anotala:

- **Con OpenSSL:** en Linux o macOS, con OpenSSL 3.0 o posterior. La parte 1 muestra cómo mirarlo. Hacés todo.
- **Con salidas guardadas:** en Windows, o si tu OpenSSL es otro. Leés los mismos archivos, escribís las mismas predicciones y usás las salidas del final. Junto a cada resultado anotá «leído», no «ejecutado».

No abras las salidas guardadas antes de escribir tu predicción. Todo son archivos en tu computadora: nada abre una conexión, y las autoridades son de prueba. No las agregues a tu sistema ni a tu navegador.

## 1. Crear la cadena (40 min)

La **terminal** es una ventana donde escribís un comando, apretás Enter y leés la respuesta. En macOS y en Linux se llama Terminal.

1. Conseguí el laboratorio: descargá [el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo.
2. Abrí la terminal y entrá en la carpeta del laboratorio. `cd` cambia de carpeta. Escribí `cd`, un espacio y la ruta hasta `tramos/criptografia/labs/12-certificados`, o arrastrá la carpeta a la ventana para que la escriba sola. Si la ruta tiene espacios, va entre comillas. Para confirmar, `ls` muestra los archivos: tiene que estar `limites.cnf`.
3. Mirá qué programa responde al nombre `openssl`:

   ```sh
   openssl version
   ```

   Tiene que decir `OpenSSL 3` o un número mayor. macOS trae otro programa con el mismo nombre, y ahí dice `LibreSSL`: no sirve para esta práctica. Si es tu caso, mirá «Si algo falla» en el README. Si no lo resolvés en 15 minutos, pasá a las salidas guardadas: aprendés lo mismo.
4. Abrí `limites.cnf` con un editor de texto. Son los límites que escribe cada autoridad al firmar. Los renglones entre corchetes son títulos. Buscá qué dicen `[intermedia]` y `[reloj]` en `basicConstraints` y en `keyUsage`: `keyCertSign` es firmar certificados, `cRLSign` es firmar listas de revocación y `digitalSignature`, firmar datos.
5. Creá la cadena. `bash` corre los comandos que están escritos en un archivo, un **script**:

   ```sh
   bash crear.sh
   ```

   Crea la carpeta `trabajo`, con un certificado (`.crt`) y una clave privada (`.key`) para `raiz`, `norte` y `reloj-07`.
6. **La predicción.** Antes de mirar el certificado del reloj, escribí qué nombre va a decir en `subject` (para quién es), cuál en `issuer` (quién lo firmó) y qué va a decir sobre si es una autoridad. Después corré:

   ```sh
   openssl x509 -in trabajo/reloj-07.crt -noout -subject -issuer -serial -ext basicConstraints,keyUsage
   ```

   `x509` es el nombre del formato de los certificados. `CN` (*common name*) es el campo donde va el nombre. `-noout` pide que no repita el archivo entero.
7. Verificá la cadena, como lo haría la mesa. Es un solo comando, y la barra `\` dice que sigue en el renglón de abajo:

   ```sh
   openssl verify -trusted trabajo/raiz.crt -untrusted trabajo/norte.crt \
       trabajo/reloj-07.crt
   ```

   `-trusted` dice en quién confía la mesa de antemano. `-untrusted` le da certificados que vinieron de afuera: los usa para armar la cadena, sin confiar en ellos. Al final va el certificado que se comprueba.

Con salidas guardadas: **salidas A**.

**Para retomar:** guardá tus predicciones y las salidas. Cada vez que abras una terminal nueva, repetí el `cd`. No borres `trabajo`: la vas a usar hasta la parte 4.

## 2. Optativa: dos lecturas en inglés (25 min)

**Esta parte es optativa.** Si la salteás, no leés en la norma quién puede firmar ni cómo se revoca. Las lecturas ya lo explican, y la parte 3 trae la única frase de la norma que usa: pasá a esa parte.

Abrí el [RFC 5280](https://www.rfc-editor.org/rfc/rfc5280.html), el documento que define este tipo de certificados en internet. Es largo: leé solo estas dos secciones, que podés buscar por su número.

1. **§4.2.1.9, Basic Constraints**, los tres primeros párrafos. *Certification path* es la cadena; *end entity*, el certificado final; *self-issued*, uno en el que coinciden quien firma y para quién es. Contestá:
   - Si un certificado no dice nada sobre si es una autoridad, ¿se puede usar su clave para comprobar otros?
   - ¿El último certificado de la cadena entra en la cuenta de `pathLenConstraint`? Buscá la frase que lo dice: es la que usa la parte 3.
2. **§3.3, Revocation**, los cuatro primeros párrafos, hasta «frequency that CRLs are issued». Un cambio de página corta el cuarto. Contestá:
   - Además de una clave expuesta, ¿qué otros dos motivos nombra para revocar?
   - ¿Qué dato del certificado se busca en la lista?
   - ¿Por qué la lista se puede repartir por servidores que no son de confianza?
   - Avisan ahora de un robo y la lista se publica una vez por semana. ¿Cuánto puede tardar en enterarse quien verifica?

**Para retomar:** guardá tus respuestas.

## 3. Tres cadenas dudosas (35 min)

1. `emitir.sh` firma un certificado. Lleva tres datos: quién firma, el nombre nuevo y qué límites le pone. Abrilo y buscá si pregunta en algún lado si quien firma tiene permiso.
2. Creá los casos. Un reloj firma a otro, y `norte` comete un error: le pone a un reloj los límites de una intermedia. Después, ese reloj firma otro:

   ```sh
   bash emitir.sh reloj-07 reloj-99 reloj
   bash emitir.sh norte reloj-08 intermedia
   bash emitir.sh reloj-08 reloj-98 reloj
   ```

3. **La predicción.** Copiá la tabla y completala antes de verificar nada. En todos, la mesa confía solo en la raíz:

   | Caso | Se verifica | Trajo los certificados de | ¿Pasa? ¿Por qué? |
   | --- | --- | --- | --- |
   | 1 | `reloj-07` | nadie | |
   | 2 | `reloj-99` | `norte` y `reloj-07` | |
   | 3 | `reloj-08` | `norte` | |
   | 4 | `reloj-98` | `norte` y `reloj-08` | |

4. Verificalos de a uno y compará:

   ```sh
   openssl verify -trusted trabajo/raiz.crt trabajo/reloj-07.crt
   ```

   ```sh
   openssl verify -trusted trabajo/raiz.crt -untrusted trabajo/norte.crt \
       -untrusted trabajo/reloj-07.crt trabajo/reloj-99.crt
   ```

   ```sh
   openssl verify -trusted trabajo/raiz.crt -untrusted trabajo/norte.crt \
       trabajo/reloj-08.crt
   ```

   ```sh
   openssl verify -trusted trabajo/raiz.crt -untrusted trabajo/norte.crt \
       -untrusted trabajo/reloj-08.crt trabajo/reloj-98.crt
   ```

5. Leé los errores. Cada uno trae un número, una profundidad (`depth`: 0 es el certificado que verificás, 1 quien lo firmó, 2 quien firmó a ese) y, en el renglón de arriba, el nombre del que tiene el problema. `openssl verify` intenta mostrar todos los que encuentra, no solo el primero.
   - En el caso 2 hay tres errores. ¿Qué renglón de `limites.cnf` explica cada uno?
   - En el caso 4 queda uno solo. ¿Qué límite siguió funcionando aunque `norte` se equivocó?
   - ¿Por qué el caso 3 da lo que da? Usá esta frase del §4.2.1.9 del [RFC 5280](https://www.rfc-editor.org/rfc/rfc5280.html#section-4.2.1.9), sobre `pathLenConstraint`: «*The last certificate in the certification path is not an intermediate certificate, and is not included in this limit*». Quiere decir que el último certificado de la cadena no es uno intermedio y no entra en ese límite.
6. El caso 1 y un reloj firmado por un desconocido, ¿se distinguen por el error? ¿Qué harías antes de decir que un reloj es falso?

Con salidas guardadas: **salidas B**.

**Para retomar:** guardá la tabla con tus predicciones y lo que dio cada caso.

## 4. El robo del martes (40 min)

1. Es lunes. `norte` publica su lista, todavía sin nada:

   ```sh
   bash publicar.sh norte norte-lunes.crl
   ```

2. El martes roban `reloj-07`. `norte` lo anota como revocado. Este paso todavía no publica nada:

   ```sh
   bash revocar.sh norte reloj-07 keyCompromise
   ```

3. `norte` publica otra lista. Miralas a las dos. `-text` pide una versión que se pueda leer; el bloque de letras y números del final es la firma:

   ```sh
   bash publicar.sh norte norte.crl
   openssl crl -in trabajo/norte-lunes.crl -noout -text
   openssl crl -in trabajo/norte.crl -noout -text
   ```

   Compará el número de serie con el que viste en la parte 1. ¿La lista nombra el reloj?
4. **La predicción.** Cinco mesas reciben el certificado de `reloj-07` el miércoles. Completá antes de correr:

   | Mesa | ¿Pide mirar listas? | Lista que tiene | ¿Pasa? ¿Por qué? |
   | --- | --- | --- | --- |
   | 1 | No | Ninguna | |
   | 2 | Sí | La del lunes, vigente | |
   | 3 | Sí | La nueva | |
   | 4 | Sí | Ninguna | |
   | 5 | No | La nueva | |

5. Corré las cinco y compará:

   ```sh
   openssl verify -trusted trabajo/raiz.crt -untrusted trabajo/norte.crt \
       trabajo/reloj-07.crt
   ```

   ```sh
   openssl verify -trusted trabajo/raiz.crt -untrusted trabajo/norte.crt \
       -crl_check -CRLfile trabajo/norte-lunes.crl trabajo/reloj-07.crt
   ```

   ```sh
   openssl verify -trusted trabajo/raiz.crt -untrusted trabajo/norte.crt \
       -crl_check -CRLfile trabajo/norte.crl trabajo/reloj-07.crt
   ```

   ```sh
   openssl verify -trusted trabajo/raiz.crt -untrusted trabajo/norte.crt \
       -crl_check trabajo/reloj-07.crt
   ```

   ```sh
   openssl verify -trusted trabajo/raiz.crt -untrusted trabajo/norte.crt \
       -CRLfile trabajo/norte.crl trabajo/reloj-07.crt
   ```

   ¿En cuáles se acepta un reloj robado? ¿Qué le falta a cada una de esas mesas?
6. **Ocho días después.** `norte` no publicó nada más. `reloj-08` no está revocado. `-attime` le dice a OpenSSL que haga de cuenta que es otro momento, contado en segundos; la cuenta entre `$((` y `))` suma ocho días a la hora de ahora. Predecí y corré:

   ```sh
   openssl verify -trusted trabajo/raiz.crt -untrusted trabajo/norte.crt \
       -crl_check -CRLfile trabajo/norte.crl \
       -attime $(( $(date +%s) + 8 * 86400 )) trabajo/reloj-08.crt
   ```

7. **La palabra OK.** Este comando tiene las opciones **después** del certificado. Correlo, y enseguida `echo $?`, que muestra el **código de salida** del último comando: 0 si salió bien, otro número si no.

   ```sh
   openssl verify -trusted trabajo/raiz.crt -untrusted trabajo/norte.crt \
       trabajo/reloj-07.crt -crl_check -CRLfile trabajo/norte.crl
   echo $?
   ```

   ¿Qué pasaría con un programa que busca la palabra `OK` en la salida? ¿Y con uno que mira el código?
8. El palomar recupera el aparato. `norte` le firma un certificado para un par de claves nuevo. Predecí si pasa con la lista que rechaza al otro, y corré:

   ```sh
   bash emitir.sh norte reloj-07b reloj
   openssl verify -trusted trabajo/raiz.crt -untrusted trabajo/norte.crt \
       -crl_check -CRLfile trabajo/norte.crl trabajo/reloj-07b.crt
   ```

Con salidas guardadas: **salidas C**.

**Para retomar:** guardá la tabla y tus respuestas. Al terminar esta parte ya podés borrar la carpeta `trabajo`.

## 5. Optativa: el programa de la mesa (25 min)

**Esta parte es optativa.** Si la salteás, no escribís el programa que decide solo. Lo que tiene que mirar ya lo probaste a mano en la parte 4, y lo que falta, que la revocada sea la intermedia, está en la tercera lectura: pasá a la parte 6.

`aceptar.sh` decide si la mesa acepta un certificado. Está empezado: arma la cadena hasta la raíz y no mira ninguna lista. `if` corre el comando y se fija en su código de salida: si es 0, va por `then`; si no, por `else`.

1. Abrilo y leé qué hay en la carpeta que recibe. `$carpeta` y `$certificado` son los dos datos que se le pasan.
2. Corré el verificador, que le presenta nueve casos nuevos a tu programa. Marca con `REVISAR` los que contesta mal:

   ```sh
   bash check.sh
   ```

   Explicá por qué falla en cada uno.
3. Agregá lo que falta para que mire **la lista de `norte`**. Va antes de `"$certificado"`, y cada renglón que agregues termina con un espacio y una barra `\`. La ruta de la lista es `"$carpeta/norte.crl"`, con comillas. Predecí cuántas marcas van a quedar y corré `bash check.sh`.
4. Quedan casos donde el problema no está en el reloj. Con la lectura 3, cambiá la opción que mira listas y agregá la lista que falta. Corré otra vez.
5. Cuando diga «Todo coincide», escribí **un caso que tu programa acepta y que igual sería un problema**. ¿Qué haría falta para frenarlo?

Con salidas guardadas: leé `aceptar.sh` y las **salidas D**. Escribí tu versión en papel, seguí con el dedo los casos marcados y decí qué contesta en cada uno. El punto 5 se contesta igual.

**Para retomar:** guardá tu `aceptar.sh` y tu respuesta. Si no la borraste antes, borrá la carpeta `trabajo`: tiene las claves de prueba.

## 6. Los pluviómetros (30 min)

En papel y **sin ayuda**. Caso ficticio.

Una red de escuelas mide la lluvia con pluviómetros que firman cada medición. Un programa recibe las mediciones y arma un mapa. La raíz de la red firmó dos intermedias, `sierra` y `costa`, y cada una firma los aparatos de su zona. Todas las fechas son de noviembre de 2026.

| | Constancia |
| --- | --- |
| A | El programa del mapa confía solo en la raíz y verifica con `-crl_check`. Busca una lista nueva cuando vence la que tiene |
| B | El lunes 9 a las 8:00, el programa bajó la lista de `sierra`. Dice que la próxima es el lunes 16 |
| C | El miércoles 11, la técnica de `sierra` descubrió que la clave privada de `pluvio-31` estaba desde el martes en una carpeta pública. Lo revocó, y a las 10:00 publicó una lista nueva que lo nombra |
| D | El jueves 12, el programa aceptó una medición de 300 mm con el certificado de `pluvio-31`. La firma pasa. Los vecinos midieron 4 mm |
| E | El viernes 13, en una prueba, el programa usó la lista del 11: rechazó a `pluvio-31` y aceptó a `pluvio-30` |
| F | Desde el lunes 2, el programa rechaza todos los aparatos de `costa`, con un solo error: `CRL has expired`. `costa` no publica una lista desde octubre |

Este es el informe que circula:

1. «El programa no mira las listas.»
2. «La técnica de `sierra` publicó la revocación tarde: la medición ya había sido aceptada.»
3. «El jueves, el programa todavía usaba una lista de antes de la revocación.»
4. «La medición de 300 mm la mandó alguien que encontró la clave en la carpeta.»
5. «El programa rechaza los aparatos de `costa` porque están revocados.»

Entregá:

- un dictamen de cada punto y con qué constancia: **correcto** si las constancias lo muestran, **equivocado** si alguna lo contradice, **sin sustento** si ninguna lo muestra ni lo contradice;
- la causa de que se aceptaran los 300 mm, en una frase;
- un cambio en el programa y otro en lo que hace `sierra`, para que el aviso llegue antes;
- qué necesita `pluvio-31` para volver a medir, y qué hay que hacer con `costa`;
- alguien propone que la raíz revoque a `sierra`: decidí si corresponde y por qué;
- qué comprobarías para saber que el arreglo funciona, con un caso que tiene que pasar y otro que no;
- qué no podés saber con estas constancias.

**Para retomar:** guardá tu dictamen antes de abrir la solución.

## Salidas guardadas

Son salidas reales de este laboratorio, corrido por su `probar.sh` el 23 de diciembre de 2026 en Ubuntu 24.04, con OpenSSL 3.0.13. Según la versión, el nombre puede aparecer como `CN=norte`, sin espacios.

**Salidas A.** El certificado del reloj y su verificación, de la parte 1:

```text
subject=CN = reloj-07
issuer=CN = norte
serial=0886493B2C4B56AE0622B5C985CA7F468AE267C6
X509v3 Basic Constraints: critical
    CA:FALSE
X509v3 Key Usage: critical
    Digital Signature

trabajo/reloj-07.crt: OK
```

**Salidas B.** Los casos 1 a 4 de la parte 3, en orden y separados por un renglón en blanco:

```text
CN = reloj-07
error 20 at 0 depth lookup: unable to get local issuer certificate
error trabajo/reloj-07.crt: verification failed

CN = reloj-07
error 79 at 1 depth lookup: invalid CA certificate
CN = norte
error 25 at 2 depth lookup: path length constraint exceeded
CN = reloj-07
error 32 at 1 depth lookup: key usage does not include certificate signing
error trabajo/reloj-99.crt: verification failed

trabajo/reloj-08.crt: OK

CN = norte
error 25 at 2 depth lookup: path length constraint exceeded
error trabajo/reloj-98.crt: verification failed
```

**Salidas C.** La lista nueva, sin la firma del final. La del lunes es igual, y donde esta nombra el número de serie, dice `No Revoked Certificates.`:

```text
Certificate Revocation List (CRL):
        Version 2 (0x1)
        Signature Algorithm: ecdsa-with-SHA384
        Issuer: CN = norte
        Last Update: Dec 23 18:21:41 2026 GMT
        Next Update: Dec 30 18:21:41 2026 GMT
        CRL extensions:
            X509v3 Authority Key Identifier:
                EF:28:92:CD:09:CC:EA:FF:9F:0D:C2:B6:50:16:0B:1B:71:B7:44:BB
Revoked Certificates:
    Serial Number: 0886493B2C4B56AE0622B5C985CA7F468AE267C6
        Revocation Date: Dec 23 18:21:41 2026 GMT
        CRL entry extensions:
            X509v3 CRL Reason Code:
                Key Compromise
```

Las mesas 1 a 5, en orden y separadas por un renglón en blanco:

```text
trabajo/reloj-07.crt: OK

trabajo/reloj-07.crt: OK

CN = reloj-07
error 23 at 0 depth lookup: certificate revoked
error trabajo/reloj-07.crt: verification failed

CN = reloj-07
error 3 at 0 depth lookup: unable to get certificate CRL
error trabajo/reloj-07.crt: verification failed

trabajo/reloj-07.crt: OK
```

Ocho días después:

```text
CN = reloj-08
error 12 at 0 depth lookup: CRL has expired
error trabajo/reloj-08.crt: verification failed
```

Las opciones después del certificado, sin los renglones internos de OpenSSL. El 2 del final es lo que muestra `echo $?`:

```text
Could not open file or uri for loading certificate file from -crl_check
Unable to load certificate file
Could not open file or uri for loading certificate file from -CRLfile
Unable to load certificate file
Could not read certificate file from trabajo/norte.crl
Unable to load certificate file
trabajo/reloj-07.crt: OK
2
```

El certificado nuevo:

```text
trabajo/reloj-07b.crt: OK
```

**Salidas D.** `check.sh`, con `aceptar.sh` como se entrega:

```text
bien     un reloj en regla
REVISAR  un reloj que norte revocó. Tu programa dijo: ACEPTA
bien     el mismo reloj, antes de que lo revocaran
bien     un reloj firmado por otro reloj
bien     un reloj de otra organización que trae su propia raíz
REVISAR  falta la lista de norte. Tu programa dijo: ACEPTA
REVISAR  la lista de norte está vencida. Tu programa dijo: ACEPTA
REVISAR  un reloj en regla, cuando la raíz revocó a norte. Tu programa dijo: ACEPTA
REVISAR  falta la lista de la raíz. Tu programa dijo: ACEPTA
Casos para revisar: 5 de 9
```

> **Fuente:** las dos lecturas optativas de la parte 2 son del [RFC 5280](https://www.rfc-editor.org/rfc/rfc5280.html), de D. Cooper y colegas. Las opciones de `verify`, de [openssl-verify](https://docs.openssl.org/3.5/man1/openssl-verify/) y [openssl-verification-options](https://docs.openssl.org/3.5/man1/openssl-verification-options/). Solo se enlazan. El laboratorio y los casos son propios.
