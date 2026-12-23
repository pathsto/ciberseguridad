# Solución: el informe del 26 de enero

Las equivocadas son la **2**, la **4** y la **7**.

## Las tres equivocadas

**2. Empezó después.** **Evidencia:** `flujos.log:5` es de las 14:10:00 ±6 y la última lectura, `lecturas.log:6`, de las 14:09:05 ±3. Hay 55 segundos y los márgenes suman 9. **Prueba mínima:** `python3 taller.py mostrar corregida`, y buscar las dos líneas: la conexión tiene que salir más abajo, y el par no tiene que estar en `pares.csv`. **Qué hacía falta:** notar que la frase es cierta con las horas **marcadas**: 14:07:10 cae entre las 14:06:20 y las 14:09:09. El informe dice que usa las corregidas, y acá se coló una sin corregir. Importa: si empezó después, pudo llevar los 340 archivos.

**4. Se sabe: primero la 530.** **Evidencia:** `base.log:4` y `base.log:5` son del mismo reloj, el de `catalogo`, y nadie lo ajustó en el medio. Los dos llevan el mismo error, así que las 14:31:05 van antes que las 14:31:12. **Prueba mínima:** buscar el par en `pares.csv`: no tiene que estar. **Qué hacía falta:** preguntar primero de qué reloj es cada hora. La cuenta de 7 contra 8 está bien hecha; es para relojes distintos.

**7. Las horas no muestran eso.** **Evidencia:** `lecturas.log:5` es de las 14:06:16 ±3 y `agente.log:5`, de las 14:06:17 ±1. Están a 1 segundo y los márgenes suman 4: el par está en duda. **Prueba mínima:** buscarlo en `pares.csv`: tiene que estar. **Qué hacía falta:** no leer el orden de la lista como un resultado. Acá además la lógica dice lo contrario: un servidor no entrega lo que todavía no le pidieron.

## Las que se sostienen y se les parecen

- **1.** `ingresos.log:3` marcó 14:07:20 y corregida es 14:01:08 ±8. La lectura es de las 14:06:03 ±1.
- **3** usa la misma cuenta que la 4 y está bien. `ingresos.log:4`, 14:09:56 ±8, y `flujos.log:5`, 14:10:00 ±6, son de dos relojes: 4 segundos contra 14.
- **5.** De las 13:59:28 ±8 a las 14:06:03 ±1 hay 395 segundos. En el peor caso son 386, y seis minutos son 360.
- **6.** Desde las 15:10:00 el reloj de `puesto-1` marca de más 0 segundos, con ±1. Antes era ±8.
- **8** se parece a la 7 porque también habla de pocos segundos. La diferencia es que `agente.log:4` y `agente.log:5` son del mismo reloj: si adelantaba, adelantaba en las dos.
- **9.** De las 14:09:05 ±3 a las 14:12:38 ±1 hay 213 segundos. En el peor caso, 209. Con la hora de `base.log:3`, 207. Tres minutos son 180.
