# El parte del archivo · 20 min

**Caso didáctico ficticio.** Un archivo municipal prueba su rotuladora. La tabla reúne los seis envíos de una ronda local completa, reordenados: cada modo se ensayó una vez con LUNA y una vez con RAMA. Se muestran solo los primeros cuatro bytes de cada payload TCP. Para revisar el parte se taparon tres marcas recibidas. El guion indica un dato retirado, no una falla de entrega.

| Fila | Puerto de origen | Puerto de destino | Bytes de payload | Comienzo del payload | Modo según extremo | Marca recibida |
| --- | --- | --- | ---: | --- | --- | --- |
| A | 51692 | 55000 | 26 | 17 03 03 00 | TLSv1.3 | — |
| B | 52112 | 55000 | 4 | 41 4d 41 52 | inverso | RAMA |
| C | 51571 | 55000 | 4 | 41 4e 55 4c | inverso | — |
| D | 53189 | 55000 | 4 | 52 41 4d 41 | directo | RAMA |
| E | 51504 | 55000 | 4 | 4c 55 4e 41 | directo | LUNA |
| F | 53231 | 55000 | 26 | 17 03 03 00 | TLSv1.3 | — |

El turno usó un filtro de pantalla para payloads de al menos cuatro bytes. El puerto de origen identifica cada ensayo dentro de esta tabla. Para documentar la recepción, el archivo exige una constancia del receptor en la columna final.

Hay **tres errores** en el parte. Antes de comprobar, elegí los renglones que discutirías. Para cada error citá la evidencia que lo refuta, una corrección y la prueba mínima con estas filas o con tu laboratorio. Defendé también dos renglones que mantendrías. No necesitás crear otra ronda.

1. Para cotejar B con D anotamos la misma marca recibida y dos payloads de distinto orden.
2. En C, la búsqueda de LUNA en orden directo da cero coincidencias en los cuatro bytes.
3. El registro de C acredita la llegada de LUNA al invertir los cuatro grupos del envío.
4. En B y D coincide el puerto de destino, pero los dos puertos de origen son distintos.
5. El informe del turno cuenta dos envíos visibles luego de aplicar el filtro de tamaño.
6. Comparando longitud y prefijo de A y F podemos adjudicar la marca LUNA a esta última.
7. Comparando C y E podemos proponer LUNA para ambas pese al orden diferente de partida.
8. Los cuatro grupos visibles en A coinciden con los de F hasta el límite de la muestra.
9. Un filtro que pida más de cuatro bytes deja a la vista solo A y F, las dos de 26.
