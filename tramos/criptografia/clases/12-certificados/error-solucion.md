# Solución: la guía para sumar la zona sur

Las equivocadas son la **2**, la **4** y la **6**.

## Las tres equivocadas

**2. Anotar no es avisar.** `revocar.sh` escribe en el registro de `sur`, que está en su computadora. Las mesas miran la lista que tienen, y esa no cambió. **Evidencia y prueba mínima:** publicar una lista, correr `revocar.sh` y verificar con la lista de antes: da `OK`. Es lo que pasó en la parte 4 con `norte-lunes.crl`. **Qué hacía falta:** publicar una lista nueva con `publicar.sh` y que cada mesa la reciba.

**4. El certificado nuevo le sirve también a quien copió la clave.** La lista nombra números de serie, no claves. El certificado nuevo tiene otro número y no está en la lista. **Evidencia y prueba mínima:** en la parte 4, `reloj-07b` se acepta con la misma lista que rechaza a `reloj-07`. Ese tenía una clave nueva. Con la clave vieja la lista contestaría igual, porque no la mira, y la copia volvería a servir. **Qué hacía falta:** un par de claves nuevo, además del certificado nuevo.

**6. El reloj emitido por error se acepta.** `pathlen:0` cuenta las autoridades que quedan **en el medio**, y el último certificado de la cadena no entra en la cuenta, aunque diga `CA:TRUE`. **Evidencia y prueba mínima:** en la parte 3, `reloj-08` se emitió con los límites de una intermedia y dio `OK`. Lo que se rechazó, con error 25, fue `reloj-98`, el que firmó `reloj-08`. **Qué hacía falta:** leer sobre cuál de los dos actúa el límite. `pathlen:0` frena el daño del error, no el error. El reloj mal emitido se revoca y se emite de nuevo.

## Las correctas que se les parecen

- **1** es correcta: sin la intermedia la cadena no llega a la raíz. Es el error 20 de la parte 3.
- **3** es correcta: la firma cubre toda la lista. No dice que sea la última: para eso hay que mirar las fechas.
- **5** es correcta: `emitir.sh reloj-07 reloj-99 reloj` termina sin quejarse, y el rechazo aparece recién en `openssl verify`.
- **7** es correcta: la raíz se firma a sí misma, y eso lo puede hacer cualquiera.
- **8** es correcta: es el error 12, y no hay ningún reloj revocado.
- **9** es correcta: sin `-crl_check`, `reloj-07` da `OK` aunque esté revocado.

Los atajos no sirven acá: las equivocadas no son las más largas ni las más cortas, y la 3 y la 8, que hablan las dos de la lista, son correctas.
