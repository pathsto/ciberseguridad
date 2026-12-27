# Solución: el informe del taller

Las equivocadas son la **3**, la **5** y la **7**.

## Las tres equivocadas

**3. El registro no se detuvo.** El evento t-01 trae `errorCode: AccessDenied`: se pidió detenerlo y se rechazó. Además, hay eventos después de esa hora. **Bien escrita:** «A las 10:34:02, la sesión `galeria` pidió detener el registro y se rechazó». **Qué hacía falta:** mirar `errorCode` y no solo `eventName`. **Prueba mínima:** `python3 registro.py ver taller t-01`, que trae este renglón:

```text
  "errorCode": "AccessDenied",
```

**5. No se puede saber.** Las lecturas de las fotos no se anotaban: recién las elige t-04, a las 15:20:00. Que no figure ningún pedido es lo que se vería con cero visitas y con mil. **Bien escrita:** «Entre las 09:04:40 y las 15:20:00 las lecturas de las fotos no se anotaban: no sabemos quién las abrió». **Qué hacía falta:** preguntar si ese pedido habría quedado escrito. **Prueba mínima:** `python3 registro.py ver taller t-04`. En `dataResources` está el depósito de las fotos, y ningún evento anterior lo elige. Lo dice también la lista de lo que se sabe del registro.

**7. Fue la sesión `galeria`, no la de Lucio.** El `arn` de t-08 termina en `publicar/galeria`, y t-05 muestra que esa sesión la tomó el programa `galeria`. El rol es de los dos. **Bien escrita:** «Lo pidió la sesión `galeria`, que tomó el programa del mismo nombre». Que Lucio se lo haya pedido al programa tampoco se puede saber. **Qué hacía falta:** leer el `arn` hasta el final y buscar quién abrió esa sesión. **Prueba mínima:** `python3 registro.py ver taller t-08`, que trae este renglón:

```text
    "arn": "arn:aws:sts::777788889999:assumed-role/publicar/galeria",
```

## Las que se sostienen

- **1:** t-02 no trae `errorCode`. El `arn` termina en `publicar/lucio`. Habla de la sesión, y no de más.
- **2** se parece a la 3: un pedido que figura y no se cumplió. Esta lo dice bien. La sostiene el `errorCode` de t-08.
- **4:** t-06 tiene `accountId: anonymous` y `errorCode: AccessDenied`. Las lecturas de ese depósito sí se anotaban.
- **6:** t-07 y t-05, por `eventName` y `sourceIPAddress`: `203.0.113.50` y `198.51.100.60`.
- **8** habla del mismo evento que la 4. Hay una dirección y ningún nombre; una dirección no es una persona.
- **9:** los valores de `dataResources` en t-04 nombran a los dos depósitos, y no trae `errorCode`.

La diferencia entre la 4 y la 5 es la que más importa: las dos hablan de alguien sin cuenta, y solo una habla de un depósito cuyas lecturas se anotaban.
