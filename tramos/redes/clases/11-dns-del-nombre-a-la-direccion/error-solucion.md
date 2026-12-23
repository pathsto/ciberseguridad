# Solución: la guía de nombres de la cooperativa

Las equivocadas son la **3**, la **5** y la **8**. Las pruebas se corrieron con `nombres.py`. El programa aplica las reglas de la clase, así que muestra lo que dicen las reglas, no lo que hace un servidor de verdad.

## Las tres equivocadas

**3. No hay ningún aviso.** El servidor con autoridad no lleva una lista de quién preguntó. El TTL existe justamente porque nadie avisa: es el plazo después del cual hay que volver a consultar la fuente. Lo que tarda no es un mensaje en camino, son copias que vencen. **Evidencia:** en el guion de la parte 3, la oficina recibe la dirección nueva recién en la primera consulta posterior a su vencimiento, y es ella la que pregunta. **Prueba mínima:** `python3 nombres.py reloj redes/bicis.txt redes/bicis-dia.txt`. A las 10:02:00 la oficina contesta `203.0.113.20` sin preguntarle a nadie, un minuto después del cambio. A las 10:06:00, con la copia vencida, vuelve a consultar a `ns-bicis`. **Qué hacía falta:** preguntarse cómo sabría el servidor a quién avisarle. Sí hay avisos entre los servidores con autoridad de una misma zona, cuando uno copia los datos de otro. A los resolvers, no.

**5. El TTL nuevo no alcanza a las copias viejas.** Quien preguntó justo antes guardó la dirección vieja por 3600 segundos, no por 60. **Evidencia:** la cuenta de la lectura 2 usa el TTL que **tenía** el registro viejo. **Prueba mínima:** en una copia de `redes/bicis.txt`, poné TTL 3600 a `turnos`. Escribí un guion con tres líneas: a las 16:59:59 `casa pregunta turnos.bicis.test A`; a las 17:00:00 `cambia ns-bicis turnos.bicis.test 60 A 203.0.113.80`, y a las 17:30:00 la misma pregunta. Da `203.0.113.20`, con 1799 segundos por delante. **Qué hacía falta:** seguir a una copia guardada antes del cambio y no a una consulta nueva.

**8. SERVFAIL no habla del nombre.** Dice que el resolver no pudo conseguir la respuesta. Si el nombre faltara y `ns-bicis` contestara, el socio recibiría NXDOMAIN. **Evidencia:** en las fallas A y B de la parte 2, `turnos` existe en la zona y el resultado es SERVFAIL. **Prueba mínima:** `python3 nombres.py resolver redes/falla-a.txt turnos.bicis.test A` da SERVFAIL con el registro en su lugar, y `python3 nombres.py resolver redes/bicis.txt fichas.bicis.test A` da NXDOMAIN con el nombre ausente. Es al revés de lo que dice la guía. **Qué hacía falta:** preguntar quién habló. Hay que revisar los servidores de la zona y la delegación. El nombre puede faltar además, pero este resultado no lo muestra.

## Las correctas que se les parecen

- **1** es correcta: `ns-raiz` da la dirección de `ns-test` y `ns-test`, la de `ns-bicis`. Son las direcciones de ayuda.
- **2** es correcta: es una derivación. Se parece a la 8 porque también «no contestó lo que le pedían», pero esta respuesta dice cómo seguir.
- **4** es correcta: cada resolver tiene su copia y su vencimiento. Es lo que la 3 intenta explicar, sin inventar un aviso.
- **6** es correcta y usa los mismos números que la 5. Las copias con 3600 vencen a las 16:30, antes del cambio. Las que se guardaron justo antes de las 17:00 duran 60 segundos. Además se limita a los resolvers que respetan el TTL.
- **7** es correcta: NODATA vale para el tipo por el que se preguntó. El registro `A` sigue ahí.
- **9** es correcta: el «no» dura 120 segundos, el menor de los dos números del SOA. Si probó 60 segundos antes, le quedan hasta 60 más. El «puede» importa: otro resolver no tiene esa copia.

Los atajos no sirven acá: hay un par sobre el TTL con una correcta y una equivocada, pero la 3 y la 8 no tienen pareja, y las equivocadas no son las más largas de la lista.

> **Fuente:** el TTL como plazo para volver a consultar, del §3.2.1 de [RFC 1035](https://www.rfc-editor.org/rfc/rfc1035.html). Los avisos entre servidores con autoridad de una misma zona, del §3.2 del [manual de BIND](https://bind9.readthedocs.io/en/stable/chapter3.html). NXDOMAIN, NODATA y el SOA, de los §§2 a 5 de [RFC 2308](https://www.rfc-editor.org/rfc/rfc2308.html). Solo se enlazan. El caso y las afirmaciones son propios.
