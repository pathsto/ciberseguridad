# Con qué clave: la lista va aparte

## Pasa, ¿con la clave de quién?

«La firma pasa» es una frase a medias. Falta decir **con qué clave pública**. Cualquiera puede crear un par de claves en un segundo y firmar lo que quiera. Esa firma pasa, con la clave pública de quien la hizo.

Por eso el agente necesita saber de antemano qué claves acepta. Tiene una **lista de claves permitidas**:

| Nombre | Clave pública |
| --- | --- |
| `irene` | `4f0c…` |
| `bruno` | `a91e…` |

La clave privada se protege para que nadie la **lea**. La lista se protege para que nadie la **cambie**: puede ser pública, pero quien agregue una fila puede dar órdenes. Tiene que llegar al agente por un camino distinto del que usan las órdenes, y no puede estar donde escriba quien las manda.

## Un caso resuelto: la clave viene en el mensaje

Llega este mensaje:

```text
texto     Abrir la compuerta 3 durante 40 minutos
clave     irene
firma     81d2…
publica   c77b…
```

Trae adentro la clave pública para comprobarlo. ¿Qué hacemos?

1. **¿Pasa con la clave que trae?** Sí. Pero eso dice solo que quien armó el mensaje tenía la privada de `c77b…`. No dice de quién es.
2. **¿Es la clave que la lista tiene para `irene`?** No: la de la lista es `4f0c…`.
3. **¿Pasa con la de la lista?** No. **Se rechaza.**

El nombre `irene` también lo escribió quien armó el mensaje. Es una pista para buscar en la lista, no una prueba.

Que un mensaje traiga una clave no lo vuelve falso. Hay sistemas que la mandan adentro y después comprueban, por otro lado, de quién es. El error es usarla solo porque vino.

## Firmado para otra cosa

Irene firma también **simulacros**: órdenes de prueba para un programa que dibuja el canal en una pantalla y no mueve agua. El texto es idéntico al de una orden real. Si alguien copia un simulacro firmado y se lo manda al agente, ¿qué pasa? Los bytes son los que firmó Irene, y la clave está en la lista.

Para separar los usos, ML-DSA acepta un dato más, el **contexto** (`context` en la biblioteca): una etiqueta corta que dice para qué se firma.

| Al firmar | Al comprobar | Resultado |
| --- | --- | --- |
| `riego/orden/v1` | `riego/orden/v1` | Pasa |
| `riego/simulacro/v1` | `riego/orden/v1` | No pasa |

El agente comprueba siempre con la etiqueta de las órdenes, la que tiene escrita en su programa. No usa la que diga el mensaje. Otra manera de separar los usos es tener una clave para cada uno.

## Lo que un «no pasa» no cuenta

La biblioteca contesta lo mismo si cambió el texto, si se firmó con otra clave o si era para otro uso. Un «no pasa» alcanza para rechazar. No alcanza para acusar a alguien ni para decir que hubo un ataque: puede ser un programa que cambió un espacio en el camino.

## Para completar

El agente acepta solo a `irene` y a `bruno`, para órdenes. La primera fila está resuelta. Completá las otras:

| Dice ser de | Se firmó con la privada de | Para | ¿Pasa? ¿Por qué? |
| --- | --- | --- | --- |
| `irene` | Irene | Orden | Pasa: es la clave de la lista para ese nombre, y el uso coincide |
| `bruno` | Bruno | Simulacro | … |
| `irene` | Bruno | Orden | … |
| `carla` | Carla | Orden | … |

> **Fuente:** que una clave que viene con el registro no es de confianza solo porque lo comprueba, y que las claves permitidas se configuran aparte, de la pregunta 6 de [Verifying Third-Party Agent Execution Evidence](https://cheatsheetseries.owasp.org/cheatsheets/Verifying_Third_Party_Agent_Execution_Evidence_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es), adaptado: traducción, recorte y caso propio. Para qué sirve el contexto, de «Context-based Signing & Verification» en la documentación de [cryptography](https://cryptography.io/en/stable/hazmat/primitives/asymmetric/mldsa/), que solo se enlaza. El caso y las tablas son propios; las claves están inventadas y recortadas.
