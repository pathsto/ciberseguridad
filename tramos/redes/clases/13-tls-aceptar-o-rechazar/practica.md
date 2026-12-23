# Predecir un rechazo y arreglar su causa

La práctica suma 175 minutos en seis partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 3.

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, el README del laboratorio, los manuales y las páginas enlazadas. Sirve para buscar cómo se usa algo, no para que te den el resultado. En la parte 6, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

**Elegí una vía** y anotala:

- **Con Linux:** la máquina virtual del tramo de Arquitectura, u otro Linux con Python 3.10 o posterior, Bash, `openssl` 3 y `curl`. Hacés todo.
- **Sin Linux:** leés los mismos scripts, escribís las mismas predicciones y, donde dice «comprobá», usás las salidas guardadas del final. Junto a cada resultado anotá «leído», no «ejecutado».

No abras las salidas guardadas antes de escribir tu predicción.

**La regla de esta práctica:** la verificación no se apaga nunca, ni para probar. Si un cliente rechaza, el trabajo es encontrar la causa.

Todo pasa en `127.0.0.1`, con nombres terminados en `.test`, que están reservados para pruebas. El cliente no le pregunta a ningún DNS.

**Si algo falla, no sigas con el paso siguiente.** Anotá el comando y el mensaje, y mirá «Si algo falla» en el README.

## 1. Qué viaja cifrado (40 min)

Lo primero que vas a ver andando llega en el punto 6. Hasta ahí es preparación.

1. **De memoria**, dibujá el handshake de TLS 1.3: quién manda cada mensaje y en qué orden. Después abrí el [RFC 9846](https://www.rfc-editor.org/rfc/rfc9846.html#section-2), §2, en inglés, y leé la figura 1 con su leyenda y las tres fases que siguen. No hace falta leer el resto. Hacé una lista de los mensajes que van a la vista y otra de los que van cifrados. ¿Qué signos de la figura lo dicen?
2. Conseguí el laboratorio. Con Internet, `git clone --depth 1 https://github.com/pathsto/ciberseguridad` trae el repositorio. Entrá en `ciberseguridad/tramos/redes/labs/13-tls-aceptar-o-rechazar` en tres terminales.
3. **Leé `autoridad.sh` antes de correrlo**, y también `emitir.sh`, que es el que firma. Buscá qué archivos crean, dónde quedan y quién puede leerlos. Por ahora alcanza con eso: en la parte 2 los leés en detalle. Después corré `bash autoridad.sh` y copiá en **las tres terminales** la línea `export TLS13=…` que muestra.
4. En la primera terminal, `python3 servidor.py`. Tiene que decir «listo». Dejala a la vista.
5. **La predicción.** `mirar.py` se pone entre el cliente y el servidor, pasa los bytes y anota lo que puede leer sin claves. Si pedís `reservas.remo.test`, ¿qué nombres `.test` va a leer en cada sentido? ¿Va a ver el certificado? ¿Y la respuesta?
6. En la segunda terminal, `python3 mirar.py`, que espera hasta 5 minutos. En la tercera, el cliente, hacia el puerto de `mirar.py`:

   ```sh
   python3 cliente.py 8129 reservas.remo.test
   ```

   Marcá en la salida de `mirar.py` hasta dónde llega lo que va a la vista, y comparalo con tu lista.
7. `mirar.py` atiende una sola conexión y termina. Vas a correrlo otra vez, ahora con `--tls12` al final del comando del cliente. Antes de abrirlo, escribí qué cambia. ¿En qué línea aparece el certificado? ¿Qué sigue sin leerse en las dos versiones?

Sin Linux: **salidas A**.

**Para retomar:** guardá tus listas y las dos salidas. Podés cerrar el servidor con Ctrl-C. Guardá también la línea `export TLS13=…`. Los certificados quedan en la carpeta temporal, que se puede borrar al reiniciar la máquina: si pasa, corré `autoridad.sh` de nuevo.

## 2. Leer los certificados (25 min)

1. Ahora sí, leé `emitir.sh` completo. Para firmar usamos P-384 por ahora. No es poscuántica: habrá que reemplazarla. Contestá con la línea que lo muestra: ¿quién crea la clave privada del servidor?, ¿con qué clave se firma?, ¿quién decide qué nombre queda escrito?, ¿el pedido de firma lleva la clave privada?
2. Hay cinco certificados de servidor: `bueno`, `nombre`, `vencido`, `ajeno` y `doble`. Mirá cada uno con este comando, cambiando `bueno`:

   ```sh
   openssl x509 -in "$TLS13/bueno.crt" -noout -subject -issuer -dates -ext subjectAltName
   ```

3. Hacé una tabla con una fila por certificado y tres columnas: autoridad, fecha y nombre. En cada casilla anotá «pasa» o «falla» para un cliente que pide `reservas.remo.test`, confía solo en `club.crt` y tiene el reloj de tu máquina.
4. **La predicción.** Agregá una cuarta columna: qué error va a mostrar el cliente. En la fila de `doble`, decí también qué no te va a mostrar.

Sin Linux: **salidas B**.

**Para retomar:** guardá la tabla con las predicciones. No la corrijas después: marcá al lado lo que cambió.

## 3. Cinco servidores y un cliente (30 min)

Con `servidor.py` abierto, en los puertos 8130 a 8134 están `bueno`, `nombre`, `vencido`, `ajeno` y `doble`, en ese orden. Si lo cerraste, abrilo de nuevo con `python3 servidor.py`. Se cierra solo a las 4 horas. Si cambiaste de terminal, copiá otra vez la línea `export TLS13=…`.

1. Corré el cliente contra los cinco y compará con tu tabla:

   ```sh
   python3 cliente.py 8130 reservas.remo.test
   ```

2. Mirá la primera terminal. En cada rechazo, ¿llegó un pedido HTTP? ¿Hubo conexión TCP?
3. **Cambiá una sola cosa por vez.** Antes de cada comando, predecí qué da y por qué:

   ```sh
   python3 cliente.py 8131 turnos.remo.test
   python3 cliente.py 8134 turnos.remo.test
   python3 cliente.py 8130 127.0.0.1
   python3 cliente.py 8133 reservas.remo.test --confia ajena.crt
   python3 cliente.py 8130 reservas.remo.test --confia ajena.crt
   ```

4. Probá con otro cliente. Predecí el código de salida de `curl` para el 8130, el 8132 y el 8134:

   ```sh
   curl -sS --noproxy '*' --cacert "$TLS13/club.crt" --resolve reservas.remo.test:8132:127.0.0.1 https://reservas.remo.test:8132/reservas; echo "[salida: $?]"
   ```

   Para los otros, cambiá el puerto **en los dos lugares**. ¿Alcanza el código de salida para saber cuál de las tres comprobaciones falló? En el 8134, ¿`curl` nombra la misma falla que `cliente.py`? ¿Qué te dice eso sobre arreglar solo lo que nombra el error?
5. El servidor del 8133 tiene el nombre correcto y las fechas al día. ¿Qué es lo único que lo distingue del que esperabas? ¿Qué habría pasado con el pedido si el cliente no lo comprobara? Contestá con lo que viste: no hace falta apagar nada.

Sin Linux: **salidas C**.

**Para retomar:** guardá los resultados junto a cada predicción.

## 4. Arreglar la causa (35 min)

El club decidió que los cinco servidores tienen que atender `reservas.remo.test`. Nadie sabe quién maneja la «Otra autoridad»: apareció en el servidor del 8133 y no hay ningún papel que lo explique.

**Antes de emitir**, el servidor tiene que estar abierto con los certificados viejos. Comprobalo: `python3 cliente.py 8132 reservas.remo.test` tiene que decir que venció. Si dice «No hubo conexión TCP», abrí el servidor ahora, antes de seguir. Y no cortes entre los puntos 1 y 2.

1. Empezá por `vencido`. Emití uno nuevo, sin fechas para que valga desde ahora:

   ```sh
   bash emitir.sh vencido reservas.remo.test club
   ```

   **Predecí** qué va a decir el cliente contra el 8132 si no tocás nada más. Comprobalo. Mirá también las fechas del archivo con el comando de la parte 2. ¿Quién tiene razón, el archivo o el cliente?
2. Cerrá el servidor con Ctrl-C, abrilo de nuevo y repetí el pedido.
3. Arreglá `nombre`, `ajeno` y `doble`. Para cada uno escribí primero la causa, qué cambiás y qué opción descartaste. `doble` tiene que seguir atendiendo también a `turnos.remo.test`: `emitir.sh` acepta varios nombres separados por comas.
4. Reiniciá el servidor y comprobá los cinco con `reservas.remo.test`, y `doble` también con `turnos.remo.test`. Todos tienen que dar «ACEPTADO» **sin haber tocado `cliente.py` ni usado `--confia`**.
5. Alguien propone otro arreglo para el 8133: agregar `ajena.crt` a la lista de todos los clientes. ¿Qué más pasarían a aceptar esos clientes?
6. Cerrá el servidor y borrá las claves de prueba. Mirá primero qué hay adentro:

   ```sh
   ls "$TLS13"
   rm -r -- "${TLS13:?}"
   ```

Sin Linux: compará los puntos 1 y 2 con las **salidas D**. Para el 3, escribí los comandos que usarías; los vas a comparar con la solución después de guardar tu resultado. El 5 se contesta igual, y el 4 y el 6 no los hacés.

**Para retomar:** guardá tus cuatro decisiones: causa, cambio y opción descartada.

## 5. Seis casos para decidir (15 min)

1. Corré `bash preparar.sh`. Deja en `trabajo/` seis casos, distintos para cada número de ronda. Este programa **calcula** con las reglas de la clase: no abre conexiones ni mira certificados de verdad. Sin Linux: **ronda 13**, en las salidas guardadas.
2. En `trabajo/respuestas.txt` escribí una línea por caso: la letra y `acepta`, o la letra y **todas** las comprobaciones que fallan: `nombre`, `fecha`, `autoridad`.
3. **Antes de comprobar**, anotá qué caso te da más dudas y por qué. Corré `bash check.sh`. Dice qué revisar, no la respuesta. También acepta `accepts`, `name`, `date` y `authority`.

**Para retomar:** guardá tus líneas y el número de ronda.

## 6. El informe de la radio (30 min)

Las dos vías hacen esta parte igual, en papel. Caso ficticio.

Una radio comunitaria tiene un servidor, `antena`, en 198.51.100.7. El 1 de diciembre de 2026 la radio estrenó la dirección `https://programas.radio.test`, que atiende el mismo servidor. Ese día, Tamara emitió un certificado nuevo y lo guardó en `antena`, en lugar del anterior. Es el único archivo de certificado que usa el servidor web. Dos equipos nunca pudieron entrar a la dirección nueva. Hoy es 10 de diciembre. Los dos equipos tienen bien la hora y usan un cliente que informa solo la primera falla que encuentra. La tabla resume los datos del caso, escritos para la clase; no son salidas de un programa.

| | Dónde | Qué se hizo | Resultado |
| --- | --- | --- | --- |
| A | `cabina` | Pedir `programas.radio.test`; la conexión va a 198.51.100.7 | Rechazado: el certificado no es para ese nombre |
| B | `cabina` | Pedir `vivo.radio.test`; la conexión va a la misma dirección | Aceptado |
| C | `movil` | Pedir `programas.radio.test`; la conexión va a la misma dirección | Rechazado: autoridad desconocida |
| D | `antena` | Mirar el archivo del certificado | Para `programas.radio.test` y `vivo.radio.test`; vale del 1 de diciembre de 2026 al 1 de diciembre de 2027; lo firmó la «Autoridad de la radio» |
| E | `antena` | Mirar el servidor web | Está abierto desde el 3 de noviembre; no se reinició ni releyó su configuración |
| F | `cabina` y `movil` | Mirar la lista de autoridades | `cabina` tiene la «Autoridad de la radio»; `movil`, no |

Este es el informe de Tamara:

1. «El certificado que emití está mal: hay que emitir otro con el nombre `programas.radio.test`.»
2. «En `movil` el nombre está bien, porque el error es otro.»
3. «El servidor está mostrando un certificado que no es el del archivo.»
4. «El DNS manda `programas.radio.test` a la máquina equivocada.»
5. «Mientras lo vemos, apaguemos la verificación en `cabina`: la conexión sigue cifrada.»

Entregá:

- un dictamen de cada punto: qué prueba lo sostiene o lo contradice;
- la causa de cada rechazo y el arreglo, en orden;
- qué va a decir cada cliente **después de cada arreglo**, y desde dónde lo comprobarías;
- qué no podés saber con esta evidencia.

**Para retomar:** guardá tu dictamen antes de abrir la solución.

## Salidas guardadas para la vía sin Linux

Son salidas reales de este laboratorio, corrido por su `probar.sh` el 23 de diciembre de 2026 en Ubuntu 24.04, con Python 3.12.3, OpenSSL 3.0.13 y curl 8.5.0. Con otras versiones cambian los tamaños y puede cambiar el texto de un error. Se sacaron las líneas que se repiten: «conexión TCP: abierta», que sale en todas, y en los rechazos «pedido HTTP: no se mandó». Se agregó al principio de algunas líneas el archivo, el puerto o el número de comando.

**Salidas A.** Lo que anotó `mirar.py`, primero con TLS 1.3 y después con `--tls12`. En las dos el cliente aceptó:

```text
cliente  -> servidor    512 bytes  handshake, a la vista: ClientHello
servidor -> cliente     122 bytes  handshake, a la vista: ServerHello
servidor -> cliente       1 bytes  ChangeCipherSpec
servidor -> cliente      23 bytes  datos cifrados
servidor -> cliente     554 bytes  datos cifrados
servidor -> cliente     129 bytes  datos cifrados
servidor -> cliente      69 bytes  datos cifrados
cliente  -> servidor      1 bytes  ChangeCipherSpec
cliente  -> servidor     69 bytes  datos cifrados
servidor -> cliente     250 bytes  datos cifrados
cliente  -> servidor     88 bytes  datos cifrados
servidor -> cliente     250 bytes  datos cifrados
servidor -> cliente     139 bytes  datos cifrados
cliente  -> servidor     19 bytes  datos cifrados
nombres que se leen, cliente -> servidor: reservas.remo.test
nombres que se leen, servidor -> cliente: ninguno
la respuesta del servidor no se lee
```

```text
cliente  -> servidor    210 bytes  handshake, a la vista: ClientHello
servidor -> cliente      65 bytes  handshake, a la vista: ServerHello
servidor -> cliente     534 bytes  handshake, a la vista: Certificate
servidor -> cliente     147 bytes  handshake, a la vista: ServerKeyExchange
servidor -> cliente       4 bytes  handshake, a la vista: ServerHelloDone
cliente  -> servidor     37 bytes  handshake, a la vista: ClientKeyExchange
cliente  -> servidor      1 bytes  ChangeCipherSpec
cliente  -> servidor     40 bytes  handshake, cifrado
servidor -> cliente     186 bytes  handshake, a la vista: NewSessionTicket
servidor -> cliente       1 bytes  ChangeCipherSpec
servidor -> cliente      40 bytes  handshake, cifrado
cliente  -> servidor     95 bytes  datos cifrados
servidor -> cliente     146 bytes  datos cifrados
cliente  -> servidor     26 bytes  aviso
nombres que se leen, cliente -> servidor: reservas.remo.test
nombres que se leen, servidor -> cliente: reservas.remo.test
la respuesta del servidor no se lee
```

**Salidas B.** Los cinco certificados. En todos, `subject` dice `CN = servidor de prueba`:

```text
bueno.crt    issuer=CN = Autoridad de prueba del club
             notBefore=Dec 23 17:19:33 2026 GMT
             notAfter=Dec 20 17:19:33 2036 GMT
             DNS:reservas.remo.test
nombre.crt   issuer=CN = Autoridad de prueba del club
             notBefore=Dec 23 17:19:33 2026 GMT
             notAfter=Dec 20 17:19:33 2036 GMT
             DNS:turnos.remo.test
vencido.crt  issuer=CN = Autoridad de prueba del club
             notBefore=Jan  1 00:00:00 2024 GMT
             notAfter=Mar 31 23:59:59 2024 GMT
             DNS:reservas.remo.test
ajeno.crt    issuer=CN = Otra autoridad de prueba
             notBefore=Dec 23 17:19:33 2026 GMT
             notAfter=Dec 20 17:19:33 2036 GMT
             DNS:reservas.remo.test
doble.crt    issuer=CN = Autoridad de prueba del club
             notBefore=Jan  1 00:00:00 2024 GMT
             notAfter=Mar 31 23:59:59 2024 GMT
             DNS:turnos.remo.test
```

**Salidas C.** Los cinco servidores, con `reservas.remo.test`:

```text
8130  ACEPTADO con TLSv1.3
      pedido HTTP: HTTP/1.1 200 OK
      Bote 4: libre a las 10
8131  RECHAZADO: error 62, Hostname mismatch, certificate is not valid for 'reservas.remo.test'.
8132  RECHAZADO: error 10, certificate has expired
8133  RECHAZADO: error 20, unable to get local issuer certificate
8134  RECHAZADO: error 62, Hostname mismatch, certificate is not valid for 'reservas.remo.test'.
```

El registro del servidor para esos cinco pedidos:

```text
[bueno] llegó el pedido «GET /reservas HTTP/1.1» -> 200
[nombre] no llegó ningún pedido; el cliente avisó: SSLV3_ALERT_BAD_CERTIFICATE
[vencido] no llegó ningún pedido; el cliente avisó: SSLV3_ALERT_CERTIFICATE_EXPIRED
[ajeno] no llegó ningún pedido; el cliente avisó: TLSV1_ALERT_UNKNOWN_CA
[doble] no llegó ningún pedido; el cliente avisó: SSLV3_ALERT_BAD_CERTIFICATE
```

Los cinco comandos del punto 3, en orden:

```text
1  ACEPTADO con TLSv1.3
2  RECHAZADO: error 10, certificate has expired
3  RECHAZADO: error 64, IP address mismatch, certificate is not valid for '127.0.0.1'.
4  ACEPTADO con TLSv1.3
5  RECHAZADO: error 20, unable to get local issuer certificate
```

Y `curl`, con el 8130, el 8132 y el 8134, sin las líneas de ayuda que agrega después:

```text
Bote 4: libre a las 10
[salida: 0]
curl: (60) SSL certificate problem: certificate has expired
[salida: 60]
curl: (60) SSL certificate problem: certificate has expired
[salida: 60]
```

**Salidas D.** El punto 1, con el servidor sin reiniciar, y después de reiniciarlo:

```text
Emitido vencido.crt para reservas.remo.test, firmado por club
RECHAZADO: error 10, certificate has expired

ACEPTADO con TLSv1.3
```

**Ronda 13**, armada con `casos.py`:

```text
Caso A
  el cliente pide           Reservas.Remo.test
  su reloj dice             2026-06-14 09:00
  confía en                 Autoridad del club
  el certificado nombra a   reservas.remo.test
  vale desde                2026-05-10 09:00
  vale hasta                2026-07-27 09:00
  lo firmó                  Autoridad del club

Caso B
  el cliente pide           reservas.remo.test
  su reloj dice             2026-06-14 09:00
  confía en                 Autoridad del club
  el certificado nombra a   reservas.remo.test
  vale desde                2026-06-15 09:00
  vale hasta                2026-09-13 09:00
  lo firmó                  Autoridad del club

Caso C
  el cliente pide           fotos.remo.test
  su reloj dice             2026-06-14 09:00
  confía en                 Autoridad del club
  el certificado nombra a   fotos.remo.test
  vale desde                2026-05-01 09:00
  vale hasta                2026-07-19 09:00
  lo firmó                  Otra autoridad

Caso D
  el cliente pide           reservas.sur.remo.test
  su reloj dice             2026-06-14 09:00
  confía en                 Autoridad del club
  el certificado nombra a   *.remo.test
  vale desde                2026-04-23 09:00
  vale hasta                2026-08-02 09:00
  lo firmó                  Autoridad del club

Caso E
  el cliente pide           reservas.remo.test
  su reloj dice             2026-06-14 09:00
  confía en                 Autoridad del club
  el certificado nombra a   turnos.remo.test
  vale desde                2026-05-22 09:00
  vale hasta                2026-06-14 07:00
  lo firmó                  Autoridad del club

Caso F
  el cliente pide           reservas.remo.test
  su reloj dice             2026-06-14 09:00
  confía en                 Autoridad del club
  el certificado nombra a   turnos.remo.test, reservas.remo.test
  vale desde                2026-04-19 09:00
  vale hasta                2026-07-30 09:00
  lo firmó                  Autoridad del club
```

> **Fuente:** los mensajes del handshake se leen en el §2 del [RFC 9846](https://www.rfc-editor.org/rfc/rfc9846.html). Las opciones de los scripts, en los manuales [openssl-req](https://docs.openssl.org/3.5/man1/openssl-req/) y [openssl-ca](https://docs.openssl.org/3.5/man1/openssl-ca/). Las de `curl`, en [SSL CA Certificates](https://curl.se/docs/sslcerts.html). Que `.test` está reservado para pruebas, en el §6.2 del [RFC 6761](https://www.rfc-editor.org/rfc/rfc6761.html). Todos solo se enlazan. El laboratorio y los casos son propios.
