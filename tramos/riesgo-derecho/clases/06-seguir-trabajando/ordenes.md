# La inscripción tiene que volver

**Ayuda permitida: documentación** en la parte 1: los textos enlazados, las lecturas y un diccionario. En las partes 2 a 4, **sin ayuda**: tus notas, las lecturas y una calculadora. Alcanza con papel. Todo es gratis y sin cuenta.

El caso es ficticio. No agregues datos de personas u organizaciones reales.

## 1. Leer las dos guías (25 min)

**La guía de continuidad.** Está en inglés y escrita para sistemas del gobierno de Estados Unidos: buscá las ideas, no los trámites. Abrí el [PDF](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-34r1.pdf). La página impresa 16 es la 30 del archivo: sumá siempre 14.

Leé la figura 3-2 (página 16), desde «Maximum Tolerable Downtime» hasta el final del texto principal (página 17), el comienzo de §3.5 (página 27) y «Tabletop Exercises» (página 29).

1. En la figura, ¿qué componente tiene el tiempo de recuperación (RTO) más corto? ¿Es más corto que el tiempo máximo tolerable (MTD) de todos los procesos?
2. ¿Cuál de los tres plazos no cuenta como parte del MTD, y de qué habla?
3. ¿Por qué el RTO tiene que ser normalmente más corto que el MTD?
4. ¿Qué no se hace en un ejercicio de mesa?

**La guía para pequeñas empresas.** Abrí el [PDF en español](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.1300.spa.pdf) y leé «Recuperar», la página 8 del archivo.

5. ¿Qué pide mirar en las copias antes de usarlas?
6. ¿Qué documentación ayuda a decidir el orden?

**Si un PDF no abre**, seguí con la parte 2: las lecturas alcanzan. Anotá qué preguntas quedaron sin contestar.

## 2. Dos órdenes (20 min)

**Ficha.** Caso ficticio. Una academia de idiomas inscribe estudiantes por internet a toda hora.

1. Dirección decidió los límites, que valen para cualquier día y hora: **hasta 8 horas** sin inscribir y **hasta 4 horas** de datos perdidos. Justo 8 o justo 4 todavía cumplen.
2. Un martes a las 16, un error de mantenimiento borra la configuración de cuatro sistemas. Los datos hay que traerlos de la copia.
3. Quien se inscribe usa la plataforma, que confirma en la pantalla. El correo hace falta más adelante, para mandar el enlace de la sala. Es un cambio: en la clase 1, la misma academia confirmaba por correo.
4. Mientras no hay plataforma, los pedidos se toman por teléfono y se anotan en papel. Cargarlos lleva 2 horas, siempre.
5. **La inscripción está de vuelta** cuando la plataforma anda y los pedidos en papel están cargados.
6. Darío hace todo, también la carga, una cosa por vez y sin pausas. Empieza a las 16.

| Qué | Cuánto lleva | Qué necesita antes |
| --- | --- | --- |
| Identidad: por ahí pasa quien administra los demás sistemas | 2 h | Nada |
| Base de datos | 3 h | Identidad |
| Plataforma de inscripciones | 2 h | Base de datos |
| Correo | 1 h | Identidad |
| Cargar los pedidos en papel | 2 h | Plataforma |

**Antes de calcular**, escribí si creés que llega en 8 horas.

Armá dos órdenes con las cinco filas: el que te parezca mejor para inscribir y otro que ponga el correo antes de la carga. Para cada uno anotá a qué hora termina cada cosa, cuántas horas tarda la inscripción en volver y si cumple. Después contestá:

1. ¿Se puede armar un orden que tarde menos que tu mejor? Mostralo con la cadena.
2. Para cumplir con las 8 horas, ¿a más tardar a cuántas horas de la falla tiene que andar la plataforma?

## 3. Mirar para atrás (10 min)

7. La copia de la base se hace todos los días a las 3. Queda lista en el momento, se guarda en otra empresa y abre bien.
8. Lo que se cargó en la plataforma después de la copia no está en ningún otro lado.

Calculá cuántas horas de datos se pierden ese martes y cuántas se pueden perder en el peor caso. ¿Cumple?

## 4. Tres mejoras (20 min)

- **A.** Copiar la base cada 4 horas: a las 3, 7, 11, 15, 19 y 23.
- **B.** Dejar preparada la restauración de la base. En dos pruebas llevó 1 hora y media en lugar de 3.
- **C.** Contratar a una segunda persona que recupere el correo mientras Darío sigue con lo demás. No hace otra cosa.

**Antes de calcular**, marcá cuál elegirías si pudieras pagar una sola.

Usá tu mejor orden y completá una tabla con las siete combinaciones: A, B, C, A+B, A+C, B+C y las tres.

| Mejoras | La inscripción vuelve en… | Se pierde ese martes | Se pierde en el peor caso | ¿Cumple los dos límites? |
| --- | --- | --- | --- | --- |

Después:

1. Decí cuáles cumplen los dos límites juntas y cuál es la combinación más chica.
2. Compará con la mejora que habías marcado: ¿qué límite dejaba afuera?
3. Pensá una mejora que no esté en la lista y que, sumada a A, cumpla. Escribí la suma.

Guardá en el campo de la práctica los dos órdenes, la cuenta de los datos, la tabla y las tres respuestas. Recién ahí se abre la solución.
