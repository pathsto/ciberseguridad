# Qué promete cada herramienta

## Cinco herramientas

| Herramienta | Qué clave usa | Qué da | Qué no da |
| --- | --- | --- | --- |
| **Codificar** | Ninguna | El dato entra donde solo pasa texto | Ninguna protección |
| **Hash** | Ninguna | Se nota un cambio, si el hash de referencia está a salvo | Lo calcula cualquiera, también quien cambió el dato |
| **MAC** | Una, compartida | Se nota un cambio hecho sin la clave | No esconde nada, y no dice cuál de los que tienen la clave lo hizo |
| **Cifrado autenticado** | Una, compartida | Lo mismo que un MAC, y además no se lee sin la clave | Tampoco dice cuál de ellos lo hizo |
| **Firma** | Un par: una privada y una pública | Se nota un cambio. Cualquiera comprueba, y solo quien tiene la privada firma | No esconde nada |

- Un **hash** es un resultado corto que sale del contenido. Si el contenido cambia, el hash también, salvo una coincidencia que con uno bueno nadie sabe encontrar. En la práctica vas a usar uno que se llama SHA-256.
- Un **MAC** (*message authentication code*, código de autenticación de mensaje) se parece a un hash, pero para calcularlo hace falta una clave. Quien recibe lo vuelve a calcular con la misma clave y compara.
- El **cifrado autenticado** (*authenticated encryption*) esconde el contenido y, si algo no coincide al abrirlo, avisa y no entrega nada.
- Una **firma digital** (*digital signature*) usa dos claves relacionadas. La **privada** firma y la guarda una sola parte. La **pública** comprueba y se le da a cualquiera. No es la foto de una firma en papel.

## La pregunta que separa un MAC de una firma

Con un MAC, **quien puede comprobar también puede fabricar**: las dos cosas se hacen con la misma clave. Eso está bien si todos los que la tienen confían entre sí. No sirve en dos casos:

- comprueba mucha gente, y nadie de ese grupo tendría que poder fabricar uno;
- hay que mostrarle a otra persona cuál de los dos que tienen la clave lo hizo.

Ahí hace falta una firma.

## Si alcanzan dos, la que pide menos

Para comprobar un aviso entre dos personas que confían entre sí, una firma también funciona. Pero agrega un par de claves para cuidar sin cubrir nada que se haya pedido. En esta clase usamos una regla simple: **de las que cumplen todo lo pedido, la que necesita menos claves**. Primero ninguna, después una compartida, después un par. Si empatan, como un MAC y el cifrado autenticado, la que no agrega algo que nadie pidió.

Es una regla para decidir, no una prohibición. Si elegís una mayor, escribí qué agrega.

## Un caso para completar

Caso ficticio. La planta que seca las algas anota la humedad de cada lote en un archivo y se lo manda a la oficina. La humedad no es secreta. El archivo pasa por la computadora de un transportista, que cobra más si el lote figura seco. Dante, de la planta, propone: «Al lado del archivo ponemos su hash. Si alguien lo cambia, Delia lo recalcula y se da cuenta».

1. **¿Qué tiene que pasar?** Que se note si alguien cambió la humedad.
2. **¿Contra quién?** Alguien que puede escribir en el archivo, y también en el hash que va al lado.
3. **¿Quién puede tener una clave?** Dante y Delia. El transportista, no.

Así que la propuesta no alcanza, porque quien cambia el archivo también puede ___.

Pensá cómo termina la frase y con qué herramienta lo resolverías. Lo vas a contestar en el chequeo.

> **Fuente:** qué da cada herramienta y que quien comprueba un MAC también puede calcularlo, de los §§4.2 a 4.2.3 de la [SP 800-175B Rev. 1](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-175Br1.pdf); el cifrado autenticado, de su §4.3. Es de Elaine Barker, NIST, dominio público en EE. UU. Cambios: traducción, resumen y tabla propia. Que al abrir algo alterado no se entrega nada, del §2.2 del [RFC 5116](https://www.rfc-editor.org/rfc/rfc5116.html), que solo se enlaza. La regla de elegir la que pide menos claves y el caso son propios.
