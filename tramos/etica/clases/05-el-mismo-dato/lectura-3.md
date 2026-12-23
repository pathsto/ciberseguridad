# Sin nombre no quiere decir sin persona (11 min)

**Caso ficticio.** Un gimnasio quiere mostrarle a una fisioterapeuta qué lesiones aparecen, para armar una clase. Saca los nombres y le queda esto. Cada fila es una persona distinta:

| Fila | Nació en | Barrio | Lesión |
|---|---|---|---|
| 1 | 1990 | Puerto | hombro |
| 2 | 1993 | Puerto | rodilla |
| 3 | 1971 | Cerro | espalda |
| 4 | 1978 | Cerro | espalda |
| 5 | 1985 | Cerro | rodilla |
| 6 | 1989 | Cerro | hombro |

Una vecina sabe que cierta persona está en la planilla, nació en 1985 y vive en Cerro. Hay una sola fila así: la 5. Ahora sabe qué lesión tiene. No hizo falta el nombre.

## Dos clases de columnas

- El año y el barrio no señalan a nadie por separado. **Juntos**, a veces sí. Se llaman **cuasi-identificadores** (*quasi-identifiers*): son lo que alguien de afuera puede conocer.
- La lesión es el **dato sensible** (*sensitive attribute*): lo que esa persona de afuera todavía no sabe y no tendría que enterarse.

Pasa también a gran escala. Con datos del censo de Estados Unidos de 1990, Latanya Sweeney estimó que el código postal de cinco cifras, el sexo y la fecha de nacimiento probablemente alcanzaban para distinguir al 87 % de la población. Es una estimación de ese país y ese año, no una regla para cualquier planilla.

## Contar repeticiones

La cuenta se hace **solo con los cuasi-identificadores**. En la planilla del gimnasio hay seis combinaciones de año y barrio, y las seis aparecen una sola vez.

Una salida es hacer menos preciso el año. Con décadas quedan tres grupos:

| Nació en | Barrio | Filas | Lesiones |
|---|---|---|---|
| 1990 a 1999 | Puerto | 2 | hombro, rodilla |
| 1980 a 1989 | Cerro | 2 | rodilla, hombro |
| 1970 a 1979 | Cerro | 2 | espalda, espalda |

Ahora la vecina llega a dos filas y no puede saber cuál es la de esa persona. Cuando cada combinación aparece al menos *k* veces, se dice que la planilla cumple **k-anonimidad** (*k-anonymity*). Acá *k* es 2: manda el grupo más chico, no el promedio. La otra salida es sacar una columna entera.

Hay un costo. Con décadas ya no se puede contestar cuántas personas nacieron antes de 1975. Si alguien necesitaba eso, conviene cortar los años justo ahí y volver a contar.

## Hasta dónde llega la cuenta

- **Una fila única no prueba que alguien haya sido reconocido.** Dice que quien conozca esos datos, y sepa que la persona está en la planilla, puede encontrar su fila.
- **No hay un número mágico.** La agencia española de protección de datos dice que un *k* más alto protege más y puede quitar información útil. Pide buscar un equilibrio, no da una cifra para todos.
- **La cuenta no mira la columna sensible.** Mirá otra vez el tercer grupo. Tiene dos filas, igual que los otros. ¿Qué puede saber la vecina de alguien que está ahí? Pensalo antes del chequeo.

## Leé la fuente

Abrí la [nota técnica de la agencia española](https://www.aepd.es/guias/nota-tecnica-kanonimidad.pdf), en español, y leé la **sección III**, de la página 2 a la 4. Compará sus tablas 1 y 2: una cumple con *k* igual a 2 y la otra no. Buscá qué filas lo explican.

## Para llevarte

- Un uso de datos tiene cinco piezas. Si cambia una, la decisión puede cambiar.
- Antes de pedir un dato, preguntá qué deja de poder hacerse sin él.
- Sin nombres, contá las combinaciones que alguien de afuera podría conocer. Manda el grupo más chico.
- Después de contar, mirá la columna sensible y a quién le vas a dar la planilla.

> **Fuentes:** Agencia Española de Protección de Datos, [La k-anonimidad como medida de la privacidad](https://www.aepd.es/guias/nota-tecnica-kanonimidad.pdf), secciones II a V, y Latanya Sweeney (2000), [Simple Demographics Often Identify People Uniquely](https://dataprivacylab.org/projects/identifiability/paper1.pdf), resumen, © de la autora. Las dos, solo enlace y resumen con palabras propias. La planilla del gimnasio es propia.
