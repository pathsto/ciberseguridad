# Solución: el disquete de la sala

Tus frases pueden ser otras. La imagen es la misma para todos, así que los números y los hashes tienen que coincidir. Las salidas son de `leer.py`, corrido el 27 de diciembre de 2026 con Python 3.14.

## 1. Tres textos

- **Qué se marca:** la información del directorio que apunta a dónde está el archivo. El NIST dice que el archivo «is typically not erased from the media». El sistema puede pisar una parte o todo «at any time».
- **Los otros 25 KB:** son espacio sin usar dentro de la última unidad (*slack space*) y «may hold residual data such as portions of deleted files».
- **`0xE5`:** que la entrada se borró o está disponible. Quien recupera tiene que reemplazar ese byte por un carácter común: la letra original no está.
- **Un cluster libre** lleva el número cero.

## 2. Recibir la imagen

Los tres hashes son el de `disquete.sha256`. Que coincidan dice que tu copia es igual a la imagen que te dieron. No dice qué le pasó al disquete antes.

## 3. Treinta y dos bytes a mano

```text
$ python3 leer.py xxd trabajo/copia.img 9728 160
00002600: 4755 4941 2020 2020 5458 5420 0000 0050  GUIA    TXT ...P
00002610: e55e 265f 0000 8052 e55e 0200 1405 0000  .^&_...R.^......
00002620: e54f 4349 4f53 2020 5458 5420 0000 c04b  .OCIOS  TXT ...K
00002630: ec5e 1e5f 0000 8090 fa5e 0500 640b 0000  .^._.....^..d...
00002640: e549 5354 4120 2020 5458 5420 0000 4089  .ISTA   TXT ..@.
00002650: 135f 155f 0000 405d 145f 0b00 5e07 0000  ._._..@]._..^...
00002660: e54f 4e56 454e 494f 5458 5420 0000 0080  .ONVENIOTXT ....
00002670: 175f 175f 0000 8084 175f 0f00 4005 0000  ._._....._..@...
00002680: 4752 494c 4c41 2020 5458 5420 0000 0048  GRILLA  TXT ...H
00002690: 265f 265f 0000 c04b 265f 0900 5a09 0000  &_&_...K&_..Z...
```

| Entrada | Nombre | Primer cluster | Tamaño |
| --- | --- | --- | --- |
| 4 | `_OCIOS.TXT` | `0500` → `0x0005` = 5 | `640b` → `0x0b64` = 2.916 |
| 5 | `_ISTA.TXT` | `0b00` → `0x000b` = 11 | `5e07` → `0x075e` = 1.886 |
| 6 | `_ONVENIO.TXT` | `0f00` → `0x000f` = 15 | `4005` → `0x0540` = 1.344 |

La primera entrada, `GUIA.TXT`, tiene un `e5` en el segundo renglón, y no está borrada: solo cuenta el **primer** byte de la entrada. Ahí es parte de una fecha.

**La entrada 5** puede ser `LISTA`, `PISTA` o `VISTA`, entre otras. Con la entrada sola no se elige.

## 4. Predecir

La entrada 3 ocupa los sectores 33 a 35, que son los clusters 2 a 4. La 7 está partida:

```text
$ python3 leer.py istat trabajo/copia.img 7
Directory Entry: 7
Allocated
File Attributes: File, Archive
Size: 2394
Name: GRILLA.TXT

Directory Entry Times:
Written:	2027-09-06 09:30:00 (UTC)
Accessed:	2027-09-06 00:00:00 (UTC)
Created:	2027-09-06 09:00:00 (UTC)

Sectors:
40 41 46 47 48 
```

Son los clusters 9, 10, 15, 16 y 17. No están seguidos: así que «los borrados estaban seguidos» es una suposición, y puede fallar.

```csv
entrada,nombre,tamano,primer_cluster,clusters,ocupados,prediccion,coincide
4,_OCIOS.TXT,2916,5,5-10,9-10,en parte,no
5,_ISTA.TXT,1886,11,11-14,ninguno,completo,si
6,_ONVENIO.TXT,1344,15,15-17,15-17,nada,no
```

La cuenta de la 4: 2.916 ÷ 512 = 5,7, que son seis clusters. Si predijiste otra cosa, no la cambies: vale más saber qué no viste.

## 5. Sacar, comparar y abrir

```text
$ python3 revisar.py recuperados
bien   recuperado-4.txt: su hash NO es el de antes de borrar
bien   recuperado-5.txt: su hash es el de antes de borrar
bien   recuperado-6.txt: su hash NO es el de antes de borrar

Esta parte está.
```

- **El 4 mide 2.916 bytes, lo mismo que su entrada, y no está completo.** El corte cae en el byte 2.048, en la mitad de un renglón:

  ```text
  $ grep -a -n "^056" trabajo/recuperado-4.txt
  57:056  Irma C.  cuota pendiente   Sabado 21 de agosto de 2027                  
  ```

  Lo que sigue es el comienzo de la entrada 5. Se lee de corrido, y ese es el peligro.
- **El 5** es igual al original.
- **El 6** mide 512 bytes, y su entrada dice 1.344. Es un pedazo de `GRILLA.TXT`, desde el jueves a la mañana. Del convenio no hay ni una letra. Tampoco quedó un resto en lo que `GRILLA.TXT` no llenó de su último cluster: con `xxd -s 24922 -l 166 trabajo/copia.img` se ven solo ceros. No podía quedar: del convenio había 320 bytes en ese cluster, si estaba en clusters seguidos, y `GRILLA.TXT` ocupa 346.
- **`istat` de la 4** muestra los sectores 36 a 39, 42 y 43: los clusters 5 a 8, 11 y 12. No es dónde estaba el archivo. Es lo que `icat` lee hoy: saltea el 9 y el 10, que están ocupados, y completa con el 11 y el 12, que eran de la entrada 5.

Los clusters 5 a 8 tienen los primeros 2.048 bytes de la lista: 55 socios enteros y uno cortado.

## 6. Lo que se le contesta a Marta

```text
archivo_4: En el disquete hubo un archivo _OCIOS.TXT de 2.916 bytes. Se recuperó una parte: lo que se lee llega al socio 055 y el 056 está cortado. Lo que sigue es de otro archivo. Si _OCIOS.TXT estaba en clusters seguidos, dos de los seis los ocupa hoy GRILLA.TXT.
archivo_5: En el disquete hubo un archivo _ISTA.TXT de 1.886 bytes. Lo recuperado es igual al original, porque coincide con el hash guardado antes de borrarlo. Es un listado de 40 pistas.
archivo_6: En el disquete hubo un archivo _ONVENIO.TXT de 1.344 bytes. De su contenido no se recuperó nada: lo que devuelve icat es un pedazo de GRILLA.TXT.
quien_los_borro: Este disquete no lo dice. La entrada no guarda qué cuenta ni qué persona lo hizo, ni cuándo. Habría que preguntar quién usó el disquete y ver si el equipo de la sala lleva algún registro.
leyeron_la_lista: No se sabe. La entrada tiene como fecha de acceso el 30 de agosto: puede ser alguien que la leyó, o un programa que recorrió el disquete. No dice cuál de las dos cosas pasó ni si alguien la copió.
```

- **«Si `_OCIOS.TXT` estaba en clusters seguidos»** es una suposición. Lo que se lee la apoya para los cuatro primeros, que tienen la lista en orden. De los otros dos no hay prueba en la imagen: se ve recién en `armar.py`.
- **Con esa misma suposición, se puede acotar cuándo se borró `_OCIOS.TXT`:** antes de que `GRILLA.TXT` ocupara los clusters 9 y 10. La última escritura de `GRILLA.TXT` es del 6 de septiembre a las 9:30, si el reloj del equipo estaba bien. De `_ISTA.TXT` no se puede decir lo mismo: nadie ocupó sus clusters.
- **A Marta** no se le dice «recuperé la lista». Se le dice que hay 55 socios, que el resto falta y que conviene buscar otra copia.

La bitácora de referencia:

```csv
numero,hora_hecho,hora_anotado,quien,tipo,que,motivo,evidencia,corrige
1,2027-09-09T14:05:00Z,2027-09-09T14:07:00Z,ivan,accion,Copiar original.img a copia.img y comparar los hashes: coinciden,Trabajar sin tocar el original,"SHA-256 1338bb84…5e7d, en disquete.sha256",
2,2027-09-09T15:20:00Z,2027-09-09T15:22:00Z,ivan,hecho,"De los tres borrados, solo el de la entrada 5 coincide con el hash de antes",,revisar.py recuperados y hashes-antes.csv,
3,2027-09-09T15:30:00Z,2027-09-09T15:31:00Z,ivan,pregunta,¿Hay otra copia de la lista de socios?,"En el disquete, la lista se corta en el socio 056",recuperado-4.txt,
```

**El nombre de la entrada 5** era `LISTA.TXT`. El texto habla de pistas, y eso hacía pensar en `PISTA`. El contenido ayuda a imaginar el nombre y no lo prueba.

## 7. El taller de relojería

| Entrada | Nombre | Tamaño | Primer cluster | Si estaban seguidos |
| --- | --- | --- | --- | --- |
| 4 | `_RECIOS.TXT` | `6c07` → 1.900 | 8 | 8 a 11 |
| 5 | `_EDIDOS.TXT` | `a406` → 1.700 | 10 | 10 a 13 |
| 6 | `_LIENTES.TXT` | `d007` → 2.000 | 20 | 20 a 23 |

2. **La 4 no se puede dar por completa, y lo más probable es que no lo esté.** Los clusters 10 y 11 eran de la 4 y de la 5. La 5 se creó 17 días después de la última escritura de la 4, así que escribió encima. Que hoy estén libres solo dice que las dos se borraron. `icat` va a devolver 1.900 bytes: la mitad de precios y la mitad de pedidos. Todo esto supone que los dos archivos estaban seguidos y que las fechas son ciertas. Abrirlo muestra si es así.
3. **De la 5:** hubo un archivo `_EDIDOS.TXT` de 1.700 bytes, y puede estar completo. Ninguna entrada que se vea escribió ahí después. Para afirmarlo falta algo de afuera: una copia, un hash o alguien que tenga los pedidos en papel.
4. **Los 512 bytes de la 6 son de `TURNOS.TXT`,** que ocupa hoy el cluster 20. Miden 512, y en `TURNOS.TXT` puede haber menos texto que eso. No quiere decir que no quede nada: los clusters 21 a 23 están libres y pueden tener el resto de la lista. `icat` no los muestra, porque se detiene en el primero. Se miran directo, con `xxd` y la posición: el cluster 21 es el sector 52, el byte 26.624.
5. **A Ramiro:** «El disquete muestra que hubo un archivo `_LIENTES.TXT`, escrito por última vez el 22 de marzo. No dice quién lo borró ni si alguien lo copió. Puedo buscar si quedó una parte. Para lo otro hay que preguntar o mirar los equipos donde se usó».

Si en la 4 escribiste «no se sabe si está completa» y explicaste el choque con la 5, también vale.

## La fila que faltaba en la segunda lectura

| Entrada | Tamaño | Primer cluster | Ocupaba | Ocupados hoy | Qué se espera |
| --- | --- | --- | --- | --- | --- |
| `_ORARIOS.TXT` | 1.800 | 19 | 19 a 22 | 21 | A lo sumo, una parte |

`icat` va a leer el 19, el 20, el 22 y el 23. El 23 no era de ese archivo, y el contenido del 21 falta en el medio.
