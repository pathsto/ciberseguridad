# Solución: la hoja de bajas

Las equivocadas son la **3**, la **5** y la **7**.

## Las tres equivocadas

**3. El ticket de un servicio no vence después que el inicial.** Ocho horas es el máximo del reino, y gana lo que llega antes. **Evidencia y prueba mínima:** `kinit -l 1m celia`, esperar unos segundos, `kvno boyas/faro.example` y `klist`: los dos renglones muestran la misma hora en `Expires`. **Qué hacía falta:** comparar las dos fechas, no recordar la duración configurada. Quien siga la hoja va a calcular mal cuándo termina una baja.

**5. Agregar una clave no saca la anterior.** El servicio prueba con la que corresponde al número de versión del ticket, y la vieja sigue en el archivo. **Evidencia y prueba mínima:** después de `ktadd`, `klist -k` muestra dos versiones, y `pedir.py` con `servicio.py` todavía dicen `ENTRA` con el ticket de antes. Recién después de `ktremove … old` dicen `RECHAZADO`. **Qué hacía falta:** sacar la vieja. En un cambio de rutina se la deja un tiempo a propósito, para no molestar a nadie; en una urgencia, no.

**7. `klist` muestra un archivo de la computadora de esa persona.** No le pregunta nada al KDC. **Evidencia y prueba mínima:** `klist` antes y después de `kadmin.local modify_principal -allow_tix celia` dice lo mismo. **Qué hacía falta:** mirar la cuenta donde está, con `kadmin.local get_principal celia`: el renglón `Attributes` dice `DISALLOW_ALL_TIX`.

## Las correctas que se les parecen

- **1** es correcta: en el laboratorio contesta `Client's credentials have been revoked`.
- **2** y **8** son correctas y dicen lo mismo desde los dos lados: quien comprueba es el servicio. Con el KDC apagado, lo que no se puede es pedir un ticket que falta.
- **4** es correcta: el servicio mira su lista en cada pedido. El ticket sigue siendo bueno, y dice quién es la persona que la lista ya no deja pasar.
- **6** es correcta: Omar no hizo nada, y su ticket viejo tampoco abre con la clave nueva. Pide otro ticket y entra.
- **9** es correcta: `servicio.py` da las dos respuestas en renglones separados.

Las equivocadas no son las más largas de la lista: la más larga, la 6, es correcta.
