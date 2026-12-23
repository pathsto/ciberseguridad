Ayuda permitida: Sin ayuda. Primero a mano, de memoria y con tus palabras. Usá después solo los materiales de la clase.

# Seis envíos · 166 min

**Caso ficticio.** Una mesa de rotulación ensaya dos marcas públicas: LUNA y RAMA. Se prueba enviarlas tal cual, con las letras al revés o por TLS 1.3. En el segundo modo el receptor vuelve a invertir las letras; no necesita una clave. La mesa quiere impedir que alguien situado en el camino recupere la marca leyendo o reordenando letras. Debés elegir un modo y decidir si alcanza con buscar la palabra en el payload para certificarlo.

Son seis pruebas independientes. Las cabeceras de red, puertos, tiempos y el orden son sintéticos. En el modo TLS dos extremos locales negocian en memoria y se guarda solo el registro de aplicación enviado, no la negociación. No es tráfico capturado. Las otras dos modalidades son controles del modelo. La hoja de recepción proviene del programa, no del observador.

**Límite:** trabajá desconectado. No captures, no elijas interfaces, no abras datos ajenos, no uses privilegios, claves ni funciones de descifrado. Si te falta una herramienta o no podés aislarla, usá la ronda impresa de abajo. No hay que instalar nada. Elegí una ronda; no sumes tiempos ni mezcles puertos.

## 1. Prepará el contraste (20 min)

Sin mirar ninguna tabla, dibujá remitente, observador y receptor. Para cada modo predecí qué vería cada uno y si el receptor podría obtener la marca. Escribí qué dos resultados serían difíciles de distinguir si solo buscaras letras en orden. Fijá un resultado que te haría retirar tu recomendación inicial.

Dividí la hoja en dos. A la izquierda poné fila, puerto de origen, destino, bytes de payload, secuencia localizada y posición. A la derecha dejá espacio para modo informado, palabra recibida, conclusión y límite. No completes la derecha todavía.

**Para retomar.** Guardá el dibujo, tus predicciones y la hoja dividida. Al volver, elegí la ronda local o la impresa antes de mirar las filas.

## 2. Reconstruí la vista intermedia (35 min)

Cada grupo de dos signos representa un byte en hexadecimal. Se usan las cifras del 0 al 9 y las letras de la a a la f. Contá grupos, no signos.

**Con herramientas ya disponibles.** Desde la carpeta del tramo, entrá en `labs/06-redes-tls`. Leé su README y ejecutá `sh preparar.sh` en una copia local limpia. El programa crea un certificado de prueba para el modo TLS. Para firmar usamos P-384 por ahora. No es poscuántica: habrá que reemplazarla. En Wireshark (visor de paquetes), sin iniciar captura, entrá en Ver → Resolución de nombres y desmarcá las opciones de resolución de direcciones de red, transporte y MAC. Después abrí el archivo `trabajo/mesa.pcap` mediante Archivo → Abrir. Si no tenés el visor, usá `trabajo/mesa.txt`. No abras aún `extremos.txt`.

Solo en Wireshark, desplegá IP y TCP en cada fila. Leé las direcciones, los puertos y la longitud de datos TCP (`tcp.len`), no el largo total. En estos paquetes fabricados el payload empieza después de 40 bytes de cabeceras, en el offset (desplazamiento) hexadecimal 0028. Podés seleccionar los datos para ubicarlos en el panel de bytes. No dependas de que el visor rotule el protocolo de aplicación.

En `mesa.txt` las cabeceras ya se omitieron: leé las direcciones y el puerto de destino en el encabezado, y el puerto de origen y la longitud en cada fila. Los grupos que siguen son el payload. En cualquiera de las dos vistas verificá el conteo a mano en una fila larga y una corta.

**En papel.** En la tabla siguiente, que proviene de una ejecución local, los grupos después de la tercera columna son todo el payload, que el programa rotula `carga(hex)`. Tapá primero la longitud y contá los grupos; destapala para contrastar. El origen de todas las filas es 127.0.0.1 y la columna «origen» da su puerto.

```text
127.0.0.1 → 127.0.0.2:55000 | fila origen bytes carga(hex)
1 51346 26 17 03 03 00 15 14 65 6d 69 36 29 a8 ab 9e a6 68 e9 7c 28 ce 69 b0 60 ee e0 59
2 51882 4 4c 55 4e 41
3 53300 4 41 4d 41 52
4 52817 26 17 03 03 00 15 80 69 d1 22 39 39 6d 08 ff 69 29 d6 ff 50 88 94 e6 e0 96 8b 5f
5 52684 4 41 4e 55 4c
6 53777 4 52 41 4d 41
```

En ambos recorridos, copiá en tu hoja los primeros y últimos dos grupos de cada fila. Antes del siguiente paso, predecí qué filas quedarían si ocultaras las que llevan hasta cuatro bytes de payload. Si usás el visor, contrastá la longitud y esos grupos con la tabla local antes de pasar al filtro.

> **Consulta posterior:** Sharpe, Warnicke y Lamping, [Wireshark User’s Guide](https://www.wireshark.org/docs/wsug_html/), §§5.2, 6.3 y 7.9, GNU GPL (cap. 13). Solo enlace, sin reproducir el manual. Procedimiento y muestras propios. Para profundizar, buscá la longitud de payload (tcp.len) y el puerto de origen (tcp.srcport) en la [referencia de campos TCP de Wireshark](https://www.wireshark.org/docs/dfref/t/tcp.html) (solo enlace).

**Para retomar.** Guardá la hoja con los seis puertos y tu predicción sobre el filtro. Retomá con la misma ronda, sin generarla de nuevo, y probá la selección.

## 3. Probá dos reglas (30 min)

En Wireshark aplicá el filtro de pantalla `tcp.len > 4`; en papel o texto cubrí las filas que no lo cumplen. Anotá los números visibles, quitá el filtro y verificá que vuelvan las seis. Explicá qué habría quedado fuera del informe si hubieras trabajado solo con la selección.

Buscá en **cada payload**, sin unir filas, las secuencias `4c 55 4e 41` (LUNA) y `52 41 4d 41` (RAMA). Marcá dónde empiezan, contando desde uno, o anotá «sin coincidencia». Repetí con las dos secuencias al revés. Documentá cómo refutarías la regla «si la búsqueda literal falla, hubo TLS». Antes de destapar la recepción, proponé una explicación para cada fila y distinguí tus hipótesis de las observaciones.

**Para retomar.** Guardá los resultados de ambas búsquedas y tus hipótesis. Al volver, anotá lo que esperás del receptor antes de consultar su hoja.

## 4. Cruzá con los extremos (30 min)

Predecí qué palabra y modo debería devolver cada puerto, marcando dudas. Recién ahora abrí `trabajo/extremos.txt`. Si trabajás en papel, consultá la **Hoja de recepción (solo ronda impresa)** al final de la práctica y volvé a este paso.

Uní las dos hojas por puerto de origen, no por orden. Verificá que cada puerto figure una vez por hoja. Para cada fila anotá si aparece literalmente la palabra **recibida** en los bytes observados. Conservá una discrepancia o el intento más difícil de refutar. Elegí dos filas de igual longitud con palabras distintas y dos que entreguen lo mismo de maneras diferentes. Escribí qué permite descartar cada contraste y qué sigue abierto.

**Para retomar.** Guardá el cruce por puerto y los dos contrastes. Retomá con la primera fila de la matriz para preparar el control.

## 5. Verificá la reconstrucción (21 min)

Armá seis líneas en orden de fila, sin títulos: `fila puerto_origen bytes_carga literal modo recibido`. Usá `si` o `no` sin tilde, copiá modo y marca tal como figuran en recepción y separá con espacios. El control ignora las líneas en blanco. Antes de comprobar, anotá el resultado esperado y el primer campo que revisarías si falla.

En la ronda local escribí esas líneas en `trabajo/respuestas.txt` y corré `sh check.sh`. Si falla, conservá el primer intento y corregí una discrepancia por vez. En papel, ocultá las respuestas, rehacé el cruce desde recepción hacia los payloads en orden inverso y compará los seis campos de cada línea. En ambos casos guardá un registro de diferencias, incluso si no hubo ninguna. El control de campos no evalúa tu explicación.

**Para retomar.** Guardá el primer intento y el registro de diferencias. Al volver, elegí las filas con las que pondrás a prueba las tres propuestas.

## 6. Emití un dictamen (30 min)

Diseñá una prueba mínima para cada propuesta: identificar el modo por el puerto de destino, identificar la palabra por tamaño y demostrar recepción solo con la vista intermedia. Para cada una escribí predicción, filas usadas, evidencia que la contradice o falta y límite. Redactá una recomendación para la mesa y otra para quien deba proteger las copias guardadas. Cambiá una condición: ahora se pierde la hoja de recepción. Reescribí las conclusiones que ya no podrías defender.

Guardá en el paso tu matriz de seis filas, dos contrastes, la predicción y el resultado del control, y ambos dictámenes. Antes de ver la referencia, adelantá qué objeción podría hacerte otra persona. No subas archivos, claves ni información personal.

**Para retomar.** Conservá tu objeción junto al dictamen. Cuando retomes, compará tu entrega con la referencia y anotá qué revisarías antes de pasar al parte.

## Hoja de recepción (solo ronda impresa)

```text
origen modo recibido
52817 TLSv1.3 LUNA
51882 directo LUNA
53777 directo RAMA
52684 inverso LUNA
51346 TLSv1.3 RAMA
53300 inverso RAMA
```
