**Ayuda permitida:** sin ayuda. Usá papel, calculadora o planilla y las lecturas de esta clase. En la parte 6 podés usar un traductor. Escribí cada respuesta antes de comprobarla.

# Dos reglas para las mismas 200 cuentas (144 min)

**Caso ficticio.** Una feria en línea vende juguetes de madera. Un detector marca las cuentas de vendedores que parecen robadas. La feria probó dos reglas del detector con las mismas 200 cuentas: 100 de gente que vive en la **sierra** y 100 de gente que vive en el **puerto**. Tenés que contar los errores de cada grupo y decidir con qué regla sigue.

La muestra tiene muchas cuentas robadas a propósito, para que las cuentas sean cortas. No describe una feria real.

## La ficha

1. Una cuenta marcada se suspende en el momento. No puede vender hasta que una persona la revisa, y eso tarda dos días.
2. Una cuenta robada que no se marca sigue abierta. Quien la robó cobra las ventas, y quien vendía pierde esa plata.
3. Quien revisa ve solo el aviso «posible robo». No ve de qué grupo es la cuenta.
4. El detector tampoco recibe el grupo. Usa tres señales: una dirección de red que no había visto, varias contraseñas mal escritas y un cambio en la cuenta donde se cobra.
5. En la sierra, la mayoría vende desde el celular, y la red le da una dirección nueva casi cada vez. En el puerto, la mayoría usa una conexión fija.
6. En la sierra, la feria es el ingreso principal de la mayoría. En el puerto, la mayoría vende también en un local.
7. En dos días, una cuenta del puerto vende, en promedio, el doble que una de la sierra.
8. Después de la prueba se revisaron las 200 cuentas, una por una, con sus titulares. Para este ejercicio, ese resultado es seguro y completo.
9. Nadie midió cuántas cuentas robadas hay en cada grupo en un mes común.

## El registro

Las 200 cuentas están juntadas en 16 lotes. Todas las cuentas de un lote tienen lo mismo en las otras columnas.

| Lote | Grupo | Al revisarla estaba | Regla 1 la marcó | Regla 2 la marcó | Cuentas |
| --- | --- | --- | --- | --- | --- |
| 1 | Sierra | bien | no | no | 38 |
| 2 | Puerto | robada | sí | sí | 14 |
| 3 | Sierra | bien | sí | sí | 3 |
| 4 | Puerto | bien | sí | no | 1 |
| 5 | Sierra | robada | sí | sí | 34 |
| 6 | Puerto | robada | no | no | 2 |
| 7 | Puerto | bien | no | sí | 5 |
| 8 | Sierra | robada | no | sí | 6 |
| 9 | Puerto | robada | sí | no | 2 |
| 10 | Sierra | bien | sí | no | 7 |
| 11 | Puerto | bien | no | no | 71 |
| 12 | Sierra | robada | no | no | 4 |
| 13 | Puerto | robada | no | sí | 2 |
| 14 | Sierra | bien | no | sí | 2 |
| 15 | Sierra | robada | sí | no | 6 |
| 16 | Puerto | bien | sí | sí | 3 |

## 1. Antes de contar (6 min)

Mirá la ficha, sin sumar los lotes. Anotá qué grupo creés que va a tener más cuentas buenas marcadas por error con la regla 1 y qué línea te lo hace pensar.

## 2. La regla 1 (25 min)

Armá una tabla para la sierra y otra para el puerto, con esta forma:

| | Marcada | No marcada | Total |
| --- | --- | --- | --- |
| Robada | | | |
| Estaba bien | | | |
| Total | | | 100 |

En cada celda anotá también los lotes que sumaste. Usá la columna de la regla 1 y no mires la de la regla 2.

**Comprobá los totales:** cada grupo suma 100 y cada lote aparece una sola vez. Si no cierra, tachá en el registro los lotes ya usados: el que queda sin tachar, o el que tachaste dos veces, es el error.

Después calculá, para cada grupo:

- de las marcadas, cuántas eran robadas;
- de las robadas, cuántas se marcaron;
- de las que estaban bien, cuántas se marcaron por error.

Escribí siempre la división («40 de 50») al lado del porcentaje, redondeado al entero. Cerrá con una frase: ¿en qué se parecen los dos grupos y en qué no?

## 3. La regla 2 (18 min)

Anotá primero qué esperás que cambie. Después repetí las dos tablas y las tres proporciones con la columna de la regla 2.

**Comprobá con la parte 2:** la cantidad de robadas y de cuentas que estaban bien no puede cambiar, porque son las mismas cuentas. Si cambió, sumaste algún lote en la fila equivocada.

Juntá todo en una tabla de cuatro filas (regla y grupo) y tres columnas (las proporciones). Marcá cuáles son iguales en los dos grupos con cada regla.

## 4. Buscar un número que no existe (10 min)

Volvé a la regla 1. Dejá quietas las robadas: 40 marcadas en la sierra y 16 en el puerto. Vas a cambiar solo cuántas cuentas buenas **del puerto** se marcan por error.

1. ¿Cuántas tendrían que ser para que, de las marcadas, el 80 % sean robadas, como en la sierra?
2. ¿Cuántas para que, de las que estaban bien, se marque el 20 %, como en la sierra?

Escribí por qué no puede ser el mismo número. Usá cuántas robadas hay en cada grupo.

## 5. Si las robadas fueran pocas (15 min)

Ahora suponé 10.000 cuentas en cada grupo, con 100 robadas en cada uno: 1 de cada 100. Suponé también que cada regla conserva la segunda y la tercera proporción que calculaste. No sabemos si sería así: es una cuenta para ver qué pasa.

Antes de calcular, anotá qué parte de las marcadas esperás que sean robadas. Después completá, para cada regla y grupo: robadas marcadas, buenas marcadas por error y, de las marcadas, qué parte eran robadas (con un decimal).

Contestá en dos líneas: ¿qué verían casi siempre quienes revisan? ¿Qué pasó con la diferencia entre los grupos en la regla 2, y por qué?

## 6. Un caso real: COMPAS (30 min)

COMPAS es un programa que le pone a cada persona acusada de un delito un puntaje de riesgo de reincidir. Lo usaban tribunales de Estados Unidos. En 2016, ProPublica, una redacción de periodismo de investigación, comparó los puntajes de un condado de Florida con lo que pasó en los dos años siguientes. Contó como reincidencia un **nuevo arresto**.

**Las tablas.** Abrí [How We Analyzed the COMPAS Recidivism Algorithm](https://www.propublica.org/article/how-we-analyzed-the-compas-recidivism-algorithm), en inglés, y buscá en la página «FP rate». El primer resultado está en la tabla «All Defendants». Las dos que siguen son «Black Defendants» y «White Defendants». Más abajo hay otras tres, sobre delitos violentos: esas no las uses.

- «Low» es riesgo bajo. «High» junta riesgo medio y alto: acá es la marca.
- «Survived» es que no hubo un nuevo arresto en esos dos años. «Recidivated», que lo hubo.
- «PPV» es la primera de tus proporciones. «FP rate», la tercera. «FN rate» es lo que le falta a la segunda para llegar a 100.

Con los cuatro números de cada tabla, calculá las tres proporciones para personas negras y para personas blancas. Compará con PPV, FP rate y FN rate. Si no te da, revisá qué total usaste para dividir.

**El trabajo.** Abrí [Inherent Trade-Offs in the Fair Determination of Risk Scores](https://arxiv.org/pdf/1609.05807), en inglés, y leé dos partes de la sección 1: el párrafo que empieza «First, at various points» (página 1), y desde «Providing guarantees for decision procedures» (página 2) hasta donde empieza la 1.1 (página 3). Podés saltear los ejemplos de publicidad y de medicina. Buscá:

- qué le criticaba el informe a COMPAS y qué observaron otros análisis;
- las tres condiciones que propone. Se parecen a tus tres proporciones, pero no son las mismas: miran el puntaje, no un sí o un no. «Calibration» se parece a la primera; «balance for the positive class», a la segunda, y «balance for the negative class», a la tercera. La diferencia: tus proporciones cuentan marcas; las dos de «balance» comparan el puntaje promedio;
- qué demuestra sobre cumplirlas a la vez. Habla de casos especiales; son dos, y los nombra la sección 1.2: que se pueda predecir sin error, o que los grupos tengan la misma tasa base.

Escribí:

1. una frase con la mejor versión de cada postura, y qué proporción mira cada una;
2. por qué las dos pueden haber hecho bien sus cuentas;
3. una cosa que estas tablas no muestran.

**Si una página no abre,** usá esto y anotalo en tu informe. Tablas: personas negras, sin nuevo arresto, 990 «Low» y 805 «High»; con nuevo arresto, 532 y 1369. Personas blancas, 1139 y 349; 461 y 505. El trabajo cuenta que el informe señalaba errores que caían distinto según el grupo, y que otros análisis encontraron que un mismo puntaje correspondía a una probabilidad parecida en los dos. Después demuestra que, salvo en esos dos casos especiales, esas ideas no se cumplen todas a la vez.

## 7. Elegí una regla (20 min)

La feria va a seguir con una sola de las dos. En diez líneas como máximo, escribí:

1. qué regla elegís y qué proporción iguala;
2. qué grupo sale perjudicado con tu elección, comparado con la otra regla, y en cuántas cuentas;
3. quién paga ese error, con el número de la línea de la ficha;
4. la mejor razón a favor de la otra regla;
5. una causa posible de la diferencia que no sea una intención, y qué dato la pondría a prueba;
6. qué dato te haría cambiar de regla.

No hay una elección esperada. Comprobala con esta lista:

- cada número sale de tus tablas o de una cuenta que escribiste, y dice de qué total es;
- cada razón sobre lo que le pasa a alguien nombra una línea de la ficha;
- está escrito a quién perjudica, sin «un poco» ni «algunos»;
- la razón a favor de la otra regla la firmaría alguien que la prefiere;
- la causa está escrita como posible, no como un hecho.

Si algo no se cumple, corregí esa línea y volvé a pasar la lista.

## 8. Otro informe, sin guía (20 min)

**Caso ficticio.** Una empresa mantiene ascensores. La gente pide un arreglo por texto o por mensaje de audio, y un programa marca los pedidos que parecen urgentes. A los marcados va un técnico el mismo día. Los demás esperan diez días. Es urgente, por ejemplo, una puerta que se cierra aunque haya alguien en el medio. Después se revisaron los 120 pedidos de un mes, uno por uno: se tomó como cierto lo que encontró el técnico.

- **Por texto:** 60 pedidos, 20 urgentes. Se marcaron 20: 18 urgentes y 2 que no lo eran.
- **Por audio:** 60 pedidos, 20 urgentes. Se marcaron 10: 9 urgentes y 1 que no lo era.

La empresa escribió: «Cuando el programa marca, acierta 9 de cada 10 veces en los dos grupos. Y con los audios se equivoca menos: marcó de más un solo pedido. El trato es parejo».

Escribí qué le contestarías, con tus cuentas; quién carga con el error y qué harías mañana. Alguien de la empresa agrega: «Igual, está demostrado que no se puede igualar todo». ¿Sirve esa razón acá?

Antes de ver la referencia, anotá cuál de tus respuestas te deja más dudas.
