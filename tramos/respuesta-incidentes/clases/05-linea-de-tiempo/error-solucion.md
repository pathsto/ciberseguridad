# Solución: el informe para Marta

Las equivocadas son la **3**, la **5** y la **8**.

## Las tres equivocadas

**3. La fecha de contenido no dice desde cuándo está.** **Evidencia:** en `cronologia.csv`, la creación de `actualizar.sh` es `2027-06-23T05:20:31Z`. La carpeta que lo contiene se creó en mayo de 2027. En el historial está el comando que pide poner la fecha de 2025. **Prueba mínima:** buscar los cuatro renglones de ese archivo y mirar el que tiene la `b`. **Qué hacía falta:** leer las cuatro fechas juntas. La de contenido se puede poner a mano; la de creación, en este disco, es de esa madrugada.

**5. La fecha de acceso guarda una lectura, no la cuenta.** **Evidencia:** en `cron.log`, el renglón que lanza `actualizar.sh` está 29 veces, cada quince minutos, de las 05:30:01 a las 12:30:01. **Prueba mínima:** `grep -c actualizar.sh trabajo/cron.log`. Tiene que dar 29. **Qué hacía falta:** recordar que un archivo guarda una sola fecha de cada tipo, y que Linux muchas veces no anota una lectura nueva. El registro es el que cuenta las veces.

**8. Hubo otro cambio, que ya no tiene fecha.** **Evidencia:** en `cambios.txt`, el 22 a las 18:10 de la hora local los horarios estaban bien, y el 23 a las 08:05 Lucía encontró uno mal y lo corrigió. Entre las dos notas alguien lo cambió. **Prueba mínima:** leer las dos notas y buscar en `cronologia.csv` una fecha para el cambio que ella encontró. No está. **Qué hacía falta:** separar «hay una sola fecha» de «hubo un solo cambio». La corrección pisó la fecha anterior.

## Las que se sostienen y se les parecen

- **1** es correcta: `auth.log` tiene un solo ingreso aceptado ese día. Las dos fallas de antes no son ingresos aceptados, y el informe no lo oculta: dice «aceptado».
- **2** es correcta: de 05:13:05 a 05:41:10, con el mismo número de proceso, 1821.
- **4** se parece a la 3: las dos usan una fecha para decir desde cuándo hay algo. La 4 usa la de creación, y habla del archivo que hay en la imagen. No dice que antes no hubiera otro: `cron.log` dice que se reemplazó.
- **6** es correcta: son 180 renglones, y 06:40:05 de la hora local es 09:40:05 en UTC. No dice que el paquete sea bueno.
- **7** se parece a la 5: las dos usan la fecha de acceso. La 7 dice cuál es la última lectura anotada, y no cuántas hubo.
- **9** es correcta: el registro muestra dos fallas y un ingreso con contraseña. No dice cómo la consiguieron.
