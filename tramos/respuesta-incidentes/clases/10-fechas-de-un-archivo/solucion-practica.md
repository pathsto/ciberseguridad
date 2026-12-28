# Solución: seis archivos y varias historias

Tus frases pueden ser otras. Las historias posibles de las seis fichas y las fechas que descartan a las otras sí tienen que coincidir. En las pruebas, vale lo que viste en tu sistema.

## 1. Dos textos

- **No mueven la de contenido** los cambios de dueño, grupo, cantidad de enlaces ni permisos: «The mtime timestamp is not changed for changes in owner, group, hard link count, or mode».
- **La de nacimiento** se pone al crear el archivo y después no cambia: «set on file creation and not changed subsequently».
- **Al copiar**, según el NIST, la de creación pasa a ser la de la copia, y «The modification time will remain intact».
- **Tres razones:** el reloj no tiene la hora correcta, la hora no se guardó con el detalle que se espera, o alguien alteró las fechas.

## 3 y 4. Las diez pruebas

Esta es la tabla en Linux con ext4 y `relatime`. Las pruebas automáticas del laboratorio la comparan en Ubuntu 24.04. En negrita, lo que se mueve.

| Prueba | Contenido | Metadatos | Acceso | Nacimiento |
| --- | --- | --- | --- | --- |
| `crear` | **ahora** | **ahora** | **ahora** | **ahora** |
| `agregar` | **ahora** | **ahora** | igual | igual |
| `leer` | igual | igual | **ahora** | igual |
| `leer-otra-vez` | igual | igual | igual | igual |
| `permisos` | igual | **ahora** | igual | igual |
| `renombrar` | igual | **ahora** | igual | igual |
| `cp` | **ahora** | **ahora** | **ahora** | **ahora** |
| `cp-p` | original | **ahora** | original | **ahora** |
| `tar` | original | **ahora** | **ahora** | **ahora** |
| `touch` | pedida | **ahora** | pedida | igual |

**El acceso del original.** Antes de `cp` era el de la primera lectura. `cp` también lee el archivo, y como `chmod` y `mv` habían movido los metadatos, esa lectura quedó anotada. Después `cp -p` leyó otra vez y no se anotó.

**Las cuatro preguntas:**

- **La frase del NIST** no se cumple con `cp` sin opciones: la copia tiene fecha de contenido nueva. Se cumple con `cp -p` y con `tar`. Una versión que vale siempre: «al copiar, la fecha de contenido puede conservarse o ser nueva; depende del programa y de sus opciones». Lo que dice de la creación se cumplió en las tres copias, en ext4.
- **La segunda lectura** no movió la fecha de acceso. Mirándola no se puede decir cuántas veces se leyó, ni que no se leyó después.
- **Quedaron sin atrasar** la de metadatos, que dice cuándo se usó `touch`, y la de nacimiento. Un contenido de 2019 en un archivo nacido hoy llama la atención, y no alcanza para decir que alguien quiso engañar: `cp -p` y `tar` dejan lo mismo.
- **La predicción** es tuya. Las que más fallan son `cp`, porque «es el mismo texto», y `leer-otra-vez`.

En macOS con APFS, la prueba guardada en `ejemplo/macos-apfs.txt` da otra cosa en el nacimiento: con `cp -p`, `tar` y `touch` también queda atrasado. La regla «el nacimiento no se atrasa» es de ext4, y no de todos los sistemas.

## 5. Seis fichas

```csv
ficha,posibles,descartadas,otro_dato
1,2 y 4,1 nacimiento; 3 contenido,"El .tar: si aparece, ver si tiene ese archivo con esa fecha. Si no, buscar en los programas de ese equipo cuál usa touch"
2,1 y 3,2 contenido; 4 nacimiento,Una copia de seguridad de antes de ayer: si el contenido es igual al de hoy no le agregaron nada
3,1 y 4,2 acceso; 3 metadatos,"Un registro del programa con el que se abre, si anota cada apertura. En las cuatro fechas no está"
4,"1, 2 y 3",4 contenido,"Una copia de seguridad del 4 de octubre: si ya estaba con ese nombre, no se escribió por primera vez ayer. Y buscar el archivo de marzo"
5,3 y 4,1 contenido; 2 metadatos,"El .tar y el otro equipo: si el .tar tiene ese archivo con fecha de 2028, y ver qué hora marca ese reloj"
6,2 y 4,1 acceso; 3 nacimiento,"El otro disco: con cp -p el original sigue ahí, y con mv ya no"
```

- **Ficha 1.** Si estuviera desde 2019, el nacimiento sería de 2019. El acceso tampoco cierra: nadie contó una lectura de ayer. `cp` sin opciones habría puesto un contenido de ayer. Las otras dos dejan lo mismo, y una es de lo más común.
- **Ficha 2.** Agregar una línea mueve el contenido, salvo que después lo vuelvan a poner. Al traerlo de otro disco, el nacimiento sería de ayer. La historia 3 muestra por qué «el contenido es de 2026» no prueba que diga lo mismo que en 2026.
- **Ficha 3.** La lectura de las 18:00 no se anota: el acceso ya era posterior a los cambios y no había pasado un día. La de ayer a las 20:00, sí: habían pasado más de 29 horas. El cambio de permisos habría movido los metadatos.
- **Ficha 4.** Son tres. Un archivo recién escrito, uno copiado y uno reemplazado por el editor dejan las mismas cuatro fechas. El `.tar` habría conservado la de marzo.
- **Ficha 5.** Una fecha futura no es imposible: el dato viene de otro reloj o de `touch`. Si le hubieran agregado una línea a las 19:00, el contenido sería de esa hora. Si nadie lo hubiera tocado después de las 18:20, los metadatos serían de esa hora.
- **Ficha 6.** `cp -p` y `mv` desde otro disco conservan también el acceso. `tar` lo deja nuevo. Si estuviera desde marzo, habría nacido en marzo.

Si en la 1, la 2, la 5 o la 6 elegiste otro dato, vale si da distinto según la historia. El historial de comandos también sirve en casi todas, si está y si nadie lo tocó.

## 6. ¿Y si el reloj estaba mal?

**Lo raro:** `archivo` recibió `contactos.csv` 39 minutos y 32 segundos antes de la hora en que ese archivo figura nacido.

**Dos explicaciones:**

- el reloj de `guiones` estaba adelantado ese día. Si es eso, por lo menos ese tiempo;
- el archivo que se mandó era otro, con el mismo nombre. Después se reemplazó, por ejemplo al guardarlo con un editor, o al borrar el anterior y copiar otro en su lugar.

**Para separarlas:** buscar en el registro de `guiones` si el reloj se corrigió, y cuánto. Otra: comparar la hora de otros archivos de ese día que también se mandaron a `archivo`. Si todos están corridos lo mismo, fue el reloj. Comparar el contenido de los dos `contactos.csv` ayuda menos: un editor puede guardar uno nuevo sin cambiar nada.

```csv
numero,hora_hecho,hora_anotado,quien,tipo,que,motivo,evidencia,corrige
1,2027-10-05T16:30:12Z,2027-10-06T12:20:00Z,ivan,hecho,Alguien creó contactos.csv a las 16:30:12Z,,ficha 4,
2,2027-10-06T12:00:00Z,2027-10-06T12:40:00Z,ivan,hecho,El disco de guiones marca 2027-10-05T16:30:12Z en las cuatro fechas de contactos.csv,No se sabe si se escribió o se copió ni si el reloj estaba bien,stat del 6 a las 12:00Z,1
3,2027-10-05T15:50:40Z,2027-10-06T12:41:00Z,ivan,hecho,archivo recibió un contactos.csv desde guiones,,registro de archivo,
4,2027-10-06T12:42:00Z,2027-10-06T12:42:00Z,ivan,pregunta,¿El reloj de guiones estaba adelantado o el archivo se reemplazó después de mandarlo?,Llegó 39 minutos y 32 segundos antes de la hora en que figura nacido,entradas 2 y 3,
```

La entrada 1 sigue ahí. La 2 dice lo que cualquiera puede volver a mirar. La 3 no se pedía: ayuda a entender la pregunta. Con este renglón todavía no se puede escribir «el reloj estaba adelantado».

## 7. El criadero

**`raciones.csv`.** El 19 a las 23:40:10 cambió algo de los metadatos.

- **Posibles:** le cambiaron el nombre o los permisos. También, que alguien haya cambiado el contenido y le haya vuelto a poner la fecha del 12 con `touch -m`.
- **Se descarta** que le hayan agregado una línea esa noche, sin nada más: el **contenido** sería del 19. También, que se haya copiado ahí esa noche: el **nacimiento** sería del 19.
- **Otro dato:** una copia de seguridad de entre el 12 y el 19. Si el contenido es igual al de hoy, no cambiaron las raciones.

**`pedidos.csv`.** El archivo que hay hoy figura nacido el 19 a las 23:41:55.

- **Posibles:** se escribió entonces; se copió con `cp` de uno más viejo; un editor lo reemplazó.
- **Se descarta** que se haya sacado de un `.tar` que lo guardaba con fecha del 10: el **contenido** sería del 10. También, que sea el mismo archivo del 10 con una línea más: el **nacimiento** sería anterior.
- **Otro dato:** el adjunto del correo. Si el texto es el mismo, los pedidos ya estaban escritos el 10.

**A Noemí, por ejemplo:** «El 19 a las 23:40, según el reloj de esa computadora, algo cambió en `raciones.csv`. Pudo ser solo el nombre o un permiso; para saber si cambiaron las cantidades hay que compararlo con una copia de antes. El archivo de pedidos que está ahí apareció un minuto y medio después, y eso no dice que se haya escrito ese día: ya había uno con ese nombre el 10. No sabemos quién fue ni si el reloj estaba bien esa noche.»

Vale otra respuesta si no dice quién, no afirma que las raciones cambiaron ni que están intactas, y nombra qué falta mirar.

## La fila que faltaba en la segunda lectura

**No cierra.** Si le hubieran agregado una línea el 14 de septiembre, el **contenido** sería de ese día. El nacimiento tampoco cierra: el archivo tendría que haber estado ahí desde antes.
