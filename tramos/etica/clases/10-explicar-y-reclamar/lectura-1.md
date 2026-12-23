# Un total cierto y una deuda falsa

## Cuatro quincenas de Vera

Caso ficticio. Un municipio paga una ayuda de **200** en cada quincena en la que una persona gana **menos de 350**. Vera pinta casas: a veces hay trabajo y a veces no. Cobró la ayuda en las dos quincenas sin trabajo.

Un programa revisa los pagos viejos. No sabe qué ganó Vera en cada quincena: solo recibe el total, **1600**. Lo divide por cuatro y pone 400 en todas.

| Quincena | Lo que ganó | ¿Le tocaba la ayuda? | Lo que pone el programa | ¿Le tocaba, según el programa? |
| --- | --- | --- | --- | --- |
| 1 | 800 | No | 400 | No |
| 2 | 0 | Sí | 400 | No |
| 3 | 800 | No | 400 | No |
| 4 | 0 | Sí | 400 | No |
| **Total** | **1600** | **2 ayudas: 400** | **1600** | **Ninguna** |

El programa concluye que Vera cobró 400 de más. No debe nada.

Fijate qué está bien: el total es cierto y la división también. Lo que falla es el paso siguiente, porque da por supuesto que **ganó lo mismo en todas las quincenas**. Un **promedio** reparte un total en partes iguales. No dice qué pasó en cada parte.

Tampoco es que el promedio falle siempre. Si Vera hubiera ganado 400 en cada quincena, el programa habría acertado. El problema es que, mirando solo el total, no se puede saber en cuál de los dos casos está.

## Pasó de verdad

En Australia, entre 2015 y 2019, el Estado usó ese paso para reclamar plata a gente que había recibido una ayuda. Se lo conoce como **Robodebt**. No hacía falta una inteligencia artificial: era una división hecha por un sistema automático, a gran escala.

Una comisión lo investigó y publicó su informe en 2023. Cuenta que el sistema tomaba los ingresos informados por quienes daban trabajo y los repartía en partes iguales entre las quincenas del período. En 2020 el gobierno anunció que devolvería lo cobrado con ese método: 746 millones de dólares australianos, a unas 381.000 personas.

## Quién tuvo que probar qué

El informe compara el antes y el después:

- **Antes**, alguien del organismo miraba el caso, hablaba con la persona y, si hacía falta, le pedía los datos a quien la había empleado.
- **Después**, la persona recibía una cifra y tenía que mostrar que estaba mal. Si no contestaba, se usaba el promedio.

A eso se lo llama **carga de la prueba** (*onus*): a quién le toca mostrar que algo es cierto. Se dio vuelta. Y para mucha gente era muy difícil, porque se hablaba de ingresos de hasta cinco años atrás.

Para revisar un caso, en esta clase usamos tres preguntas:

1. **¿Quién afirma?** Acá, el organismo afirma que hay una deuda.
2. **¿Quién puede conseguir el dato?** Quién lo tiene a mano o puede pedirlo.
3. **¿Qué pasa si nadie contesta?** Si el silencio cuenta como un sí, la decisión se apoya en algo que nadie comprobó.

No quiere decir que la persona nunca tenga que aportar nada. Quiere decir que quien afirma algo que perjudica a otra persona muestra primero de dónde lo sacó.

> **Fuente:** [Report of the Royal Commission into the Robodebt Scheme, volumen 1](https://web.archive.org/web/20241231202325if_/https://robodebt.royalcommission.gov.au/system/files/2023-07/robodebt_report_volume_1.pdf), páginas iv, xxiv, xxvi y xxix, en inglés, © Commonwealth of Australia 2023, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: traducción y resumen propios. El caso de Vera y las tres preguntas son propios.
