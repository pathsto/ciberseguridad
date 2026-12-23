# Primero la necesidad, después la pieza

## Un taller que ya conoce los nombres

Caso ficticio. Un taller hace letreros de neón. Una persona dibuja, otra dobla el vidrio y una computadora guarda los diseños. El dueño leyó sobre seguridad y llega con una lista: «Quiero AES, una firma, un certificado y algo poscuántico».

Son nombres de piezas. Falta lo primero: **qué tiene que ser cierto**, y **frente a quién**. Con eso, la pieza casi se elige sola.

## Cuatro preguntas

1. **¿Quién no tiene que leerlo?** Si nadie molesta por leerlo, no se cifra.
2. **¿Quién lo escribe y quién lo comprueba?** Si son la misma persona o el mismo equipo, alcanza una clave. Si quien comprueba no tiene que poder fabricarlo, hace falta una firma.
3. **¿Cómo llega la clave a cada uno?** Una clave secreta compartida viaja por un camino seguro. Una pública se puede repartir, pero hay que comprobar de quién es.
4. **¿Cuánto tiene que durar?** Un secreto de una semana y uno de veinte años no piden lo mismo.

## Lo que da cada pieza, y lo que no

Es el tramo entero en una tabla. La tercera columna es la que se olvida:

| Pieza | Sirve para | No dice |
| --- | --- | --- |
| Hash | Comparar con una referencia que nadie pudo tocar | Quién hizo el archivo |
| MAC | Saber que lo escribió alguien con la clave | Cuál de los que la tienen, ni si es nuevo |
| Cifrado autenticado, como AES-GCM | Que no se lea y que un cambio se note | Si es el último, o si va en otro lugar |
| Función lenta con salt | Que probar contraseñas cueste | Nada, si la contraseña es la primera de la lista |
| Derivar claves | Separar usos a partir de un secreto fuerte | No vuelve fuerte a un secreto débil |
| HPKE, con la clave pública de quien recibe | Que cifre alguien que después no puede abrir | Quién lo mandó, en el modo Base |
| Firma | Con qué clave se aprobaron estos bytes | Si es correcto, si está vigente o si ya se usó |
| Certificado | De quién es una clave, según una autoridad | Si se anuló, cuando nadie lo consulta |

## ¿Hace falta clave pública?

Con una sola clave secreta, los cálculos son rápidos. El problema es repartirla: si muchas personas tienen que hablar de a dos, hacen falta muchas claves. La clave pública resuelve el reparto y es más lenta. Por eso se combinan: la pública para firmar y para acordar una clave, y esa clave para cifrar los datos. HPKE hace eso por dentro.

A veces la clave pública sobra. Una guía del NIST, el organismo de estándares de Estados Unidos, nombra tres situaciones: cuando las partes ya comparten claves de forma segura, cuando una sola autoridad maneja todas y cuando hay una sola persona. La vas a leer en la práctica.

## Un caso resuelto

El taller hace tres pedidos:

| Pedido | Respuestas | Elección | Queda sin cubrir |
| --- | --- | --- | --- |
| La computadora guarda los diseños en un disco externo, que duerme en un galpón compartido. Los abre ella misma | No los tiene que leer nadie del galpón. Escribe y abre el mismo equipo | **AES-GCM**, con la clave fuera del disco y una segunda copia de esa clave en otro lugar | Que alguien rompa o esconda el disco |
| Cualquier cliente tiene que poder comprobar que una garantía la emitió el taller | No es secreto. Comprueba mucha gente, y nadie más tiene que poder fabricarlo | **Una firma**, y la clave pública publicada donde los clientes ya confían | Que el letrero sea bueno |
| Saber si un archivo se dañó al copiarlo a un pendrive | No es secreto y nadie ataca | **Un hash** | Un cambio hecho a propósito por alguien que también cambie el hash |

En el primero, HPKE también funcionaría. No agrega nada: el mismo equipo tendría las dos claves. En ninguno hizo falta un certificado: quienes comprueban ya saben de dónde sacar la clave.

**La pieza de más no es gratis.** Trae otra clave para cuidar, otro error posible y una falsa tranquilidad.

> **Fuente:** que la clave secreta es más rápida y pide más claves cuando hay muchas relaciones, que las dos se combinan y las tres situaciones en que la pública no hace falta, del §4.5 de la [SP 800-175B Rev. 1](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-175Br1.pdf), de Elaine Barker, NIST, dominio público en Estados Unidos. Cambios: paráfrasis en español. Que el modo Base de HPKE no prueba quién mandó, del §9.1 del [RFC 9180](https://www.rfc-editor.org/rfc/rfc9180.html), que solo se enlaza. Las cuatro preguntas, el caso y las tablas son propios.
