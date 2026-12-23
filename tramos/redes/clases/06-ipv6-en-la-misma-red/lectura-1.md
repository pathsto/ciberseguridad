# Una dirección, una sola forma de escribirla

## Cero resultados

Caso ficticio. Una imprenta le sumó IPv6 a su red. Alguien quiere saber si el plotter, la impresora de carteles, se conectó anoche. Busca `2001:DB8:20:0:0:0:0:30` en el registro y obtiene cero líneas. «No se conectó», anota.

El registro tiene cuarenta líneas del plotter. Dicen `2001:db8:20::30`. Es la misma dirección, escrita de otra manera.

## Ocho grupos

Una dirección de IPv4 tiene 32 bits. Una de IPv6 tiene **128**, y se escribe en hexadecimal: ocho grupos de cuatro cifras, separados por dos puntos. Cada grupo son 16 bits. Esta es la del plotter, completa:

```text
2001:0db8:0020:0000:0000:0000:0000:0030
```

El **prefijo** funciona como en IPv4: el número después de la barra dice cuántos bits del comienzo son iguales en toda la red. En una red local casi siempre es `/64`, la mitad justa. Los cuatro primeros grupos dicen la red y los cuatro últimos, el **identificador de interfaz** (*interface identifier*). Acá lo vamos a llamar «la parte final».

Todas las direcciones de ejemplo de esta clase empiezan con `2001:db8`. Ese bloque, `2001:db8::/32`, está reservado para documentación: no es de nadie.

## La regla fija

Abreviar está permitido, y por eso una dirección se puede escribir de muchas formas válidas. Un programa tiene que aceptarlas todas. Para **escribir**, hay una recomendación que da siempre un solo resultado. Seguí los pasos en este orden:

1. Pasá todo a **minúsculas**.
2. En cada grupo, sacá los **ceros de adelante**. Un grupo de cuatro ceros queda en `0`.
3. Buscá la serie **más larga** de grupos en `0` seguidos y reemplazala entera por `::`.
4. Si hay empate, reemplazá la **primera**.
5. Un grupo en `0` que está solo **no** se reemplaza: queda `0`.

El `::` va una sola vez. Con dos, nadie podría saber cuántos ceros van en cada lado.

Tres casos resueltos:

| Completa | Después del paso 2 | Forma fija | Qué decidió |
| --- | --- | --- | --- |
| `2001:0DB8:0020:0000:0000:0000:0000:0030` | `2001:db8:20:0:0:0:0:30` | `2001:db8:20::30` | una sola serie, de cuatro |
| `2001:0db8:0000:0000:00a0:0000:0000:0001` | `2001:db8:0:0:a0:0:0:1` | `2001:db8::a0:0:0:1` | empate de dos y dos: la primera |
| `2001:0db8:0000:0007:0400:0011:0022:0033` | `2001:db8:0:7:400:11:22:33` | `2001:db8:0:7:400:11:22:33` | un cero solo: no hay `::` |

En el último, fijate en `0400`: queda `400`. Se sacan los ceros de adelante, nunca los de atrás.

## Volver a la forma completa

Contá los grupos que se ven y restá de ocho: esos son los grupos en cero que esconde el `::`. En `2001:db8:20::30` se ven cuatro, así que faltan cuatro. Después completá cada grupo con ceros adelante hasta tener cuatro cifras.

## Para qué sirve

Dos textos distintos pueden ser la misma dirección. Antes de buscar en un registro, comparar con una lista o decir que algo no está, hay que llevar **los dos lados** a la misma forma. La búsqueda del plotter no demostró nada sobre el plotter: demostró que ese texto no estaba.

> **Fuente:** los ocho grupos, el `::` y el prefijo, de los §§2.2 y 2.3 del [RFC 4291](https://www.rfc-editor.org/rfc/rfc4291.html). La regla fija, del §4 del [RFC 5952](https://www.rfc-editor.org/rfc/rfc5952.html), que también pide aceptar las otras formas. El bloque de documentación, del [RFC 3849](https://www.rfc-editor.org/rfc/rfc3849.html). Los tres solo se enlazan. El caso, los ejemplos y el orden de los pasos son propios.
