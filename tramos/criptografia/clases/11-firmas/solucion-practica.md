# Una resolución de referencia

Las salidas son del laboratorio, corrido por su `probar.sh` en Ubuntu 24.04 con Python 3.12.3 y cryptography 51.0.1. Si la tuya dice otra cosa, vale la tuya: anotala y buscá la causa.

## 1. Una firma

Pasa, no pasa, `False` y pasa.

- La orden de 90 minutos no pasa porque la firma era de otros bytes.
- Las dos firmas de la misma orden son distintas y las dos pasan: cada una mezcla un dato nuevo al azar.
- «Compuerta» con mayúscula no pasa. Para vos dice lo mismo; los bytes son otros.
- La firma mide 3309 bytes y la orden, 39. El tamaño de la firma no depende del de la orden.

**Lo que esto no demuestra:** quién es Irene. El programa creó las claves recién y no están atadas a ninguna persona.

## 2. Las lecturas (optativa)

**NIST.** Tiene que seguir secreta la clave privada. M1 es lo que se firmó y M2, lo que llegó: pueden ser distintos, y eso es justo lo que se comprueba. La firma sola no dice cuándo se hizo. El documento es de marzo de 2020, cuatro años antes de que se normalizara ML-DSA: sirve para entender qué promete una firma, no para elegir algoritmo hoy.

**OWASP.**

| Afirmación | Resultado | Por qué |
| --- | --- | --- |
| La clave del agente firmó el registro | *Independently re-checkable* | Cualquiera lo repite con una clave pública que no controla solo la empresa |
| La compuerta se abrió, solo con el registro | *Supplier assertion* | Lo dice la empresa. La firma dice quién lo afirma, no que sea cierto |
| A las 10:06 pasó más agua por el medidor | *Independently re-checkable*, si otra persona puede revisar las anotaciones del medidor | Lo anotó un equipo que el agente no puede tocar |
| No abrió ninguna otra | *No information* | El registro no lo afirma: solo no nombra otra. Que falte una anotación no prueba que no haya pasado nada |

El medidor muestra que pasó más agua, y con eso es razonable pensar que se abrió la compuerta. No dice quién la abrió.

## 3. Seis casos

En la lista falta `ajena`: la clave existe y nadie le dio permiso.

| Mensaje | ¿Pasa? ¿Por qué? | ¿Hay que cumplirlo? |
| --- | --- | --- |
| 1 intacta | Pasa: mismos bytes, clave de la lista, mismo uso | Sí, la primera vez |
| 2 alterada | No pasa: 90 no es 40 | No |
| 3 otra clave | No pasa: dice `irene`, y la firmó `ajena` | No |
| 4 clave adjunta | No pasa: el agente usa la de la lista y no mira la adjunta | No |
| 5 otro uso | No pasa: Irene la firmó como simulacro | No |
| 6 repetida | **Pasa**: es idéntica a la 1 | **No**: la 41 ya se cumplió |

La fila donde no coinciden es la **6**. La firma contesta bien lo que se le pregunta. Falta otra pregunta.

**Con `--usar-adjunta`** cambia la 4, y pasa. La 3 no trae clave, así que se comprueba con la de Irene. En la 4, quien armó el mensaje eligió también con qué se lo comprueba: eso no prueba nada sobre Irene.

**Sin Irene en la lista** no pasa ninguna, tampoco la 1. Ella no tuvo que devolver nada, y pedírsela no alcanzaría: podría quedar una copia. Lo que le da permiso a su clave es la lista.

**El espacio** hace que no pase, aunque la orden signifique lo mismo. Por eso el agente comprueba el texto tal como llegó, antes de leerlo o acomodarlo.

**Lo que esto no demuestra:** que los mensajes 2 a 5 sean ataques. El resultado es el mismo para un error.

## 4. Quién puede fabricar

Con el MAC, la orden inventada pasa: el agente tiene la misma clave que la oficina. Con la firma no: la clave pública comprueba y no firma, y una firma hecha con otra clave no pasa con la de Irene.

- **Llegó con un MAC:** el agente no puede mostrarle a un tercero que fue Irene. La pudo hacer la oficina o el propio agente.
- **Llegó firmada:** el agente puede mostrar una firma que él no pudo fabricar. Queda abierto que otra persona haya usado la clave de Irene, porque la copió o porque encontró su computadora abierta.

**Lo que esto no demuestra:** que nadie pueda fabricar una firma jamás. Muestra que tener la clave pública no alcanza para hacerlo con esta biblioteca. Que no haya otra manera se apoya en el análisis público del algoritmo.

## 5. El agente

De las once, la versión empezada falla en cuatro: la que se firmó otra vez, la que era para otro agente y las dos vencidas. Las otras siete dependen de la firma, o hay que aceptarlas.

```python
    if orden["para"] != YO:
        return "destino"
    if ahora > orden["vence"]:
        return "vencida"
    if orden["orden"] in usadas:
        return "repetida"
    usadas.append(orden["orden"])
    return "acepta"
```

Con el paso 2 quedan tres marcas; con el 3, una; con el 4, ninguna. Los pasos 2, 3 y 4 pueden ir en otro orden entre ellos: cambia el motivo que se informa cuando hay más de uno, no lo que se rechaza. Lo que no puede cambiar es que la firma vaya primero y que el número se anote solo si la orden se acepta.

**Si te quedó una marca:**

- «la misma orden, que Irene firmó otra vez»: falta `append`, o guardaste la firma en lugar del número.
- «vencida ayer, a la tarde» o «vence mañana a la mañana»: comparaste la hora sin el día.
- «una orden de Bruno»: la rechazaste en el minuto exacto de `vence`, que todavía vale. Va `>`, no `>=`.
- «una orden para otro agente»: comparaste con un nombre ajeno, o con una parte del tuyo. Se compara con `YO` completo.

**Un caso que pasa y sería un problema.** Hay varios: una orden de 4000 minutos, una compuerta que no existe, una orden firmada con la clave robada de Irene. Los dos primeros se frenan con un control del programa: un máximo de minutos, una lista de compuertas. El último, sacando la clave de la lista cuando se sabe.

**Si se reinicia,** `usadas` queda vacía y vuelve a pasar cualquier orden que ya se cumplió y todavía no venció. Pasa hasta la hora de `vence`. Se arregla guardando los números en un archivo antes de mover la compuerta. Un vencimiento corto achica el problema y no lo elimina.

## 6. Las partituras

**Dictamen:**

1. **Sin sustento.** Ninguna constancia muestra que otra persona tenga su clave, y ninguna lo descarta. Tampoco hace falta para explicar lo que pasó: esta aprobación la firmó la propia Renata, el martes (B y C), y lo que se cambió fue el archivo (D). Cambiar la clave no evitaría que pase de nuevo.
2. **Equivocado.** La aprobación no cambió ni un byte, y la firma pasó bien (B). Lo que cambió estaba afuera de lo firmado: la aprobación dice `"archivo": "obertura.pdf"`, un nombre (A).
3. **Correcto.** El archivo se reemplazó después de la revisión y antes de imprimir (C, D, E), y las copias tienen compases que no están en lo que ella revisó (F).
4. **Equivocado.** Que siguiera vigente dice que el permiso de imprimir «obertura.pdf» no había vencido. Renata firmó el martes, y los compases aparecieron el miércoles.
5. **Equivocado.** Habría frenado esta impresión, hecha dos días después. No resuelve el problema: en esa carpeta pueden escribir cuatro personas en cualquier momento (D), y un cambio dentro de esa hora pasaría igual.

**La causa:** Renata aprobó un nombre, y el contenido de ese nombre lo podían cambiar otros cuatro.

**El arreglo:**

- **Lo que se firma** suma el hash del archivo revisado, por ejemplo `"sha256": "9b1c…"`. Un hash es una huella del contenido: si cambia el archivo, cambia la huella.
- **Lo que hace el agente** es calcular el hash del archivo que va a imprimir, compararlo con el firmado y rechazar si no coincide. Tiene que imprimir los mismos bytes que comparó, sin volver a leer la carpeta.

También sirve que Renata deje lo aprobado en una carpeta donde solo ella escriba. Ahí el control ya no es la firma, sino el permiso de esa carpeta.

**Cómo se comprueba:** con el archivo que revisó Renata, imprime. Con el mismo archivo y un compás cambiado, se rechaza, aunque la firma de la aprobación pase.

**Lo que no se puede saber:** quién reemplazó el archivo, si fue un error o una corrección pedida, y si los doce compases están bien.

El error más tentador es el 1: hay una firma y algo salió mal, así que parece que la firma falló o que robaron la clave. La constancia que lo evita es la A, leída despacio: qué dice, letra por letra, lo que Renata firmó.
