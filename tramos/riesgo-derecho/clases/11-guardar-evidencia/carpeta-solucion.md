# Solución: la carpeta y la hoja de custodia

## 1. Las dos fuentes

1. La diferencia entre el reloj del equipo y la hora UTC. Y, en cada hora anotada, si es UTC u hora local.
2. Quien normalmente no tendría acceso a esa información.
3. La tercera, quién tuvo la custodia, en qué período y cómo se guardó; y la cuarta, cuándo y cómo cambió de manos. La segunda habla de quién la manejó o la examinó: también vale si la sumaste.
4. Que esté muy restringido y documentado, y que se pueda detectar un acceso sin permiso.
5. Hacer un plan, conseguir los datos y comprobar su integridad.
6. Sobre la copia.
7. Que se capture, sin querer, información sensible que no tiene que ver con lo que se investiga. El ejemplo son historias clínicas y datos financieros.

## 2. La copia, el hash y una letra

**Punto c.** Los cinco coinciden. En Windows, cinco veces `True`.

```text
agente.log: OK
captura.png: OK
correo-1.eml: OK
correo-2.eml: OK
cuotas.csv: OK
```

**Punto d.** Falla uno solo, el que cambiaste:

```text
agente.log: OK
captura.png: OK
correo-1.eml: FAILED
correo-2.eml: OK
cuotas.csv: OK
shasum: WARNING: 1 computed checksum did NOT match
```

Los dos hashes de `correo-1.eml`, primero el de la copia y después el del original:

```text
d3bc0c415b3b135ea32e3da29468174058e373923c322d6b3a89b77684a7edd2
d59f00c606d7d79a9e7abdc628afc70398466d8d29d797b871487813b16d2a05
```

Quedaron en su lugar 5 de los 64 signos. Con 16 signos posibles, eso pasa por azar: no quiere decir que los archivos se parezcan. Si usaste un editor y no el comando, tu hash puede ser otro, porque algunos editores cambian también los finales de línea. Que no coincida con el original es lo que importa.

**Punto e.** Otra vez cinco `OK`. Si uno falla, copiaste en el sentido contrario: volvé a sacar los cinco de `entregado/`.

**Punto f.** El mismo hash, `d59f00c6…`. El nombre no entra en la cuenta.

## 3. La hoja de custodia

Son **cinco archivos y cinco pases**. Una versión que pasa el control:

```csv
archivo,sha256,quien_lo_junto,de_donde,fecha,hora,huso
agente.log,50fb839c72f4d8f1ba71aed28377620684f1ded23e595bc47b8a3b581e0e3db9,Darío,"Panel del agente, exportar",2026-12-11,13:05,UTC
captura.png,160cb82085803ddb59968208d3ee7e27f3d6a7016c467b4968dfc22313a6f2c4,Nora,Pantalla de D-207 en la plataforma,2026-12-11,10:20,UTC-3
correo-1.eml,d59f00c606d7d79a9e7abdc628afc70398466d8d29d797b871487813b16d2a05,Ivana,Casilla consultas,2026-12-11,10:12,UTC-3
correo-2.eml,a5e34554ed7d757e04c40993b1687393e357c0d331c668e4b543abd708e57660,Ivana,Casilla consultas,2026-12-11,10:12,UTC-3
cuotas.csv,f9281077978fe1c65867e6fbb6aa1db872a37f888438634e28e5ca55f93a86e1,Darío,Carpeta compartida,2026-12-11,13:31,UTC
```

```csv
que_pasa_de_manos,fecha,hora,huso,de,a,para_que
correo-1.eml y correo-2.eml,2026-12-11,10:40,UTC-3,Ivana,Darío,Reunir los archivos
captura.png,2026-12-11,10:45,UTC-3,Nora,Darío,Reunir los archivos
Pendrive con los cinco originales y la lista impresa,2026-12-11,11:30,UTC-3,Darío,Elvira,Guardarlos bajo llave
Pendrive con una copia de los cinco,2026-12-14,09:15,UTC-3,Elvira,Bruno,Escribir la explicación
Pendrive con una copia de los cinco,2026-12-15,17:40,UTC-3,Bruno,Elvira,Devolverlo
```

- **También vale** `agente.log` a las 10:05 UTC−3 y `cuotas.csv` a las 10:31 UTC−3: son los mismos momentos.
- **El error más probable** es escribir 13:05 con UTC−3. Eso lo manda tres horas para adelante, después de entregárselo a Elvira.
- **También vale** un renglón por archivo en los pases, o uno más para lo que Darío sacó de un sistema.
- **Dos pendrives, dos cadenas.** El de los originales quedó con Elvira. A Bruno le llegó otro, con una copia.

El programa no lee tus frases. Compará vos de dónde salió cada archivo y para qué fue cada pase.

## 4. Dos preguntas difíciles

**1. Qué muestra un hash del viernes.** Que los cinco archivos no cambiaron desde el viernes 11 a las 10:50. No muestra qué pasó desde el miércoles hasta ese momento: alguien pudo tocar la planilla el jueves, y el hash saldría de la planilla ya tocada. Tampoco muestra que lo anotado sea cierto.

Para cubrir lo anterior sirve algo que se haya guardado antes y en otro lado. Por ejemplo, el correo que Abril conserva en su casilla; el historial de cambios de `cuotas.csv`, si la carpeta compartida lo guarda; o el registro del proveedor del agente. Con uno alcanza, si dijiste qué archivo cubre.

**2. De qué sirve la lista en la misma carpeta.** Sirve para descubrir una copia fallada o un cambio por descuido. Contra Darío, sola, no sirve: puede cambiar un archivo, calcular el hash nuevo y escribirlo en la lista. No hace falta desconfiar de él para decirlo. También lo protege: así puede mostrar que no fue.

La impresa que tiene Elvira está donde Darío no puede escribir, y vale desde que la recibió, el viernes a las 11:30. Lo que haya pasado entre las 10:50 y las 11:30 depende de lo que cuente Darío.
