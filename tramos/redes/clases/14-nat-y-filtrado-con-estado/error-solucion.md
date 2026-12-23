# Solución: las notas del router

Las equivocadas son la **2**, la **3** y la **7**. Las pruebas se corrieron con `filtro.py`, en `labs/14-nat-y-filtrado`, con `reglas/lectura.nft`. Calculan con reglas: muestran lo que las reglas dicen, no una red.

## Las tres equivocadas

**2. El filtro ve la dirección de adentro.** El paquete llega escrito a `203.0.113.5:443`, la regla fija de traducción lo cambia a `192.168.30.80:443` y recién después pasa por `forward`. **Evidencia:** el tercer paquete del caso resuelto de la lectura 2. **Prueba mínima:** el paquete `fuera tcp 198.51.100.44:39000 > 203.0.113.5:443 S`. Con la regla como está, decide la regla 4 y pasa. En una copia con `ip daddr 203.0.113.5`, decide la política y no pasa: el «arreglo» cierra el catálogo. **Qué hacía falta:** preguntar en qué momento se traduce, y no solo qué decía el paquete al llegar.

**3. Son del mismo protocolo y van por caminos distintos.** El aviso lo manda un router lejano y va hacia la caja: **cruza** el router y lo ve `forward`. Habla de una descarga anotada, así que es `related` y ya lo deja pasar la regla 1. **Prueba mínima:** dos paquetes, `dentro tcp [2001:db8:30::20]:51000 > [2001:db8:99::7]:443 S` y `fuera icmpv6 2001:db8:77::1 > 2001:db8:30::20 packet-too-big sobre tcp [2001:db8:30::20]:51000 > [2001:db8:99::7]:443 .`. El segundo da estado `related`, `forward`, regla 1, y pasa. Una regla en `input` no lo tocaría. **Qué hacía falta:** preguntar a quién va dirigido cada mensaje, no de qué protocolo es.

**7. La política ya lo descarta.** Un `SYN-ACK` que nadie pidió, dirigido a la caja, no cumple las reglas 1, 3 ni 4. Con la 2 decide la 2; sin la 2 decide la política, que también es `drop`. **Prueba mínima:** `fuera tcp [2001:db8:99::7]:443 > [2001:db8:30::20]:51000 S.`, con el archivo como está y con una copia sin la regla 2. No pasa en ninguno; cambia quién decide. **Qué hacía falta:** seguir la lista hasta el final sin la regla, en lugar de suponer qué pasa. La regla 2 no es inútil: descarta temprano, y serviría si más abajo hubiera una regla amplia. Lo que está mal es la razón que da la nota.

## Las correctas que se les parecen

- **1** es correcta: los cinco datos de afuera serían iguales, y con uno distinto, por ejemplo el puerto del servidor, no haría falta cambiar nada. El equipo está solo en la tabla del router. Sin la tabla, un puerto afuera no lo identifica, ni siquiera cuando no cambió.
- **4** es correcta: la regla 3 no nombra direcciones, así que vale para los dos. La regla 4 nombra una de IPv4. Una misma tabla abre una cosa y cierra la otra. Sacarle la dirección a la regla 4 también abriría el catálogo, pero junto con todos los demás equipos.
- **5** es correcta y se parece a la 2: las dos hablan de qué dirección trae el paquete. En la 5 ya viene con la de adentro, no hay nada que traducir y decide la política.
- **6** es correcta: están en la misma red y se entregan las tramas directo.
- **8** es correcta: los paquetes de esas conexiones son `established` y la regla 1 los acepta antes. Para cortarlas también, la nueva tendría que ir primera.
- **9** es correcta y es la que conviene no pasar por alto: sin una cadena `input`, lo dirigido al router no tiene ni reglas ni política.

La **3** y la **9** piden las dos algo en `input`. La diferencia es a quién va el paquete: al router o a través de él.
