# Solución: la guía de la clínica

Las equivocadas son la **2**, la **6** y la **7**. Las pruebas con `avisos.py` se corrieron, en `labs/05-icmp-ttl-y-mtu`. Calculan con reglas: muestran lo que las reglas dicen, no una red.

## Las tres equivocadas

**2. Son dos fallas distintas.** *Net unreachable* lo manda un equipo que no encontró ninguna fila: se revisa **su tabla**. *Host unreachable* lo manda uno que sí la encontró y no tuvo respuesta al preguntar por la dirección: se revisa **del lado del destino**. **Evidencia:** la tabla de `r1` no tiene ninguna fila para `192.168.70.9`, así que ese equipo puede estar encendido y el aviso es el mismo. **Prueba mínima:** `python3 avisos.py mandar redes/clinica.txt recepcion 192.168.70.9` da un aviso de `r1`, tipo 3 y código 0. Con `192.168.60.99`, el aviso es de `r2`, código 1. **Qué hacía falta:** leer quién avisa y qué le faltó, no solo la palabra *unreachable*.

**6. Faltan las cabeceras.** `-s` da los datos. Con 1400 de datos el paquete mide 1400 + 8 + 20 = 1428, y el enlace admite 1400. El más grande es `-s 1372`. **Evidencia:** la cuenta, y que el MTU incluye la cabecera IP. **Prueba mínima:** `python3 avisos.py mandar redes/clinica.txt recepcion placas datos=1400` da un aviso de `r1` con MTU 1400. Con `datos=1372` llega y con `datos=1373` no. **Qué hacía falta:** preguntar, ante cada número, qué cabeceras incluye.

**7. TCP también depende de ICMP.** Los programas no lo usan de forma directa, pero su sistema necesita el aviso de «no entra» para achicar los paquetes. Sin ese aviso, la conexión se abre, lo chico pasa y las radiografías se quedan quietas: el problema que esta guía venía a evitar. **Evidencia:** el enlace de 1400 y el recorrido de la lectura 3. **Prueba mínima:** `python3 avisos.py mandar redes/clinica-muda.txt recepcion placas datos=1400` termina en `recepcion VE: nada`, y con 56 bytes de datos la respuesta llega. Ese archivo descarta solo los avisos. El filtro de la guía es más amplio: también cortaría el `ping` de 56, y el paquete grande se perdería igual de callado. **Qué hacía falta:** separar el `ping`, que es un uso de ICMP, de los avisos, que son otro. Si no se quiere contestar `ping`, se filtra ese mensaje y no todos.

## Las correctas que se les parecen

- **1** es correcta: si `r2` avisa, el paquete llegó a `r2`, y la única manera era por una fila de `r1`. No dice por qué falta el equipo.
- **3** es correcta: `r1` lo pasa con TTL 1 y `r2` lo baja a 0. Con 3 llega, porque `placas` no reenvía y no resta.
- **4** y **5** son dos correctas sobre la misma regla: el aviso va al **origen** del paquete descartado. Cambia quién mandó el paquete grande. En la 4 puede ser `recepcion`; en la 5 es `placas`.
- **8** es correcta: 1400 − 40 − 8 = 1352. En IPv6 el router nunca parte. Uno más grande solo cruza si lo parte quien lo creó, y entonces ya no va entero. Se parece a la 6, y la diferencia es que esta resta las cabeceras.
- **9** es correcta: los sondeos de los saltos 2 y 3 pasaron por `r1`, que en esta red es el único camino. Habla de reenviar, no de que `r1` esté bien configurado.

Los atajos no sirven acá: las equivocadas no son las más largas, y el par 4 y 5 es de dos correctas.
