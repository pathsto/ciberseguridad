# Lo que el total tapa (7 min)

El total es una suma. En una suma, algo que sube y algo que baja se tapan.

## Un caso resuelto

**Caso ficticio.** Un club de telescopios mira su gasto con la regla de la lectura anterior: avisa si un día pasa a la mediana por más de 6 créditos.

| Servicio | Mediana | Hoy | Diferencia |
| --- | --- | --- | --- |
| `maquinas` | 20 | 20 | 0 |
| `modelo` | 8 | 17 | **+9** |
| `almacenamiento` | 14 | 5 | −9 |
| **Total** | 42 | 42 | **0** |

1. **Mirando el total**, no pasó nada. Es 42, como siempre.
2. **Mirando por servicio**, `modelo` subió 9. Avisa.
3. ¿Por qué no se veía? Porque ese mismo día alguien borró archivos viejos, y `almacenamiento` bajó 9.

Las dos cosas pueden no tener nada que ver. «Gastamos lo mismo» no quiere decir «pasó lo mismo».

## En qué se puede separar

La FinOps Foundation pide mirar el detalle, además del total. Los proveedores suelen dar tres columnas que ayudan:

- **Servicio:** qué se usó. Máquinas, almacenamiento, un modelo.
- **Región** (*region*): en qué lugar del mundo está. Un gasto en una región que nadie usa salta a la vista, si alguien mira esa columna.
- **Etiqueta** (*tag* o *label*): un nombre que pone quien crea algo, para decir de qué trabajo es. Si nadie la puso, no sabés a quién preguntarle. Eso también es un dato.

Con más detalle se ve **dónde**. Pero no conviene mirar solo el detalle más fino: si algo sube 3 créditos en cada una de tres regiones, ninguna pasa el margen, y el servicio entero subió 9. Se miran los dos niveles.

## Lo nuevo no tiene historia

Falta una trampa. Aparece un gasto en una región donde nunca hubo nada. ¿Contra qué se compara, si no hay renglones anteriores?

Hay dos maneras de programarlo:

- «No tengo historia, así que no comparo». El gasto más raro de todos **pasa callado**.
- «Un día sin renglón es un día que costó **0**». La mediana da 0, y cualquier gasto de más de 6 avisa.

La segunda es la que sirve. Un programa que saltea lo que no conoce no falla ni da error. Solo se calla, y nadie se entera.

## Uno para completar

**Caso ficticio.** En un taller de luthiers, donde se hacen guitarras, todo corre en la región `sur`. Hoy se ve esto:

| Servicio y región | Mediana | Hoy |
| --- | --- | --- |
| `maquinas / sur` | 30 | 29 |
| `maquinas / oeste` | sin renglones hasta ayer | 8 |
| `correo / sur` | 12 | 5 |

Completá en tu hoja, con el mismo margen de 6:

- El total pasa de… a…, así que el aviso por total…
- El servicio `maquinas` pasa de… a…, así que el aviso por servicio…
- En `maquinas / oeste` la mediana es…, porque…

Para comparar: de 42 a 42, y no avisa. De 30 a 37, que son 7 más, y avisa, pero no dice dónde. Es 0, porque un día sin renglón costó 0: avisa y muestra el lugar.

> **Fuentes:** mirar por servicio, por cuenta y por etiqueta además del total, adaptado de «Definition» en [Anomaly Management](https://www.finops.org/framework/capabilities/anomaly-management/), de la FinOps Foundation, en inglés, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: traducción, resumen y ejemplos propios. El club y el taller son inventados.
