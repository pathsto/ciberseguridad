En una fábrica de vinagre alguien firmó que acepta un riesgo. La firma parece prolija y no vale. Armás el inventario, ordenás los riesgos con cuentas, separás lo que ya funciona de lo prometido y decidís qué hacer con esa hoja.

<!-- con-niveles
**Usa clases para profundizar en todo el desafío:** la 1, la 2 y la 3. Si hiciste solo las esenciales, dejalo para cuando hagas esas clases.
-->

- **Ayuda permitida: las lecturas de las clases 1 a 3.** El asistente entra recién cuando terminaste, si querés pistas.
- **Dónde se hace.** En papel, con calculadora, o en un archivo tuyo. Si vas a usar un asistente, conviene un archivo, para poder pegarlo. Podés cortar al terminar cualquier parte.

## El caso

Caso ficticio, con números inventados. Una fábrica de vinagre de once personas les vende a restaurantes y almacenes. Trabaja ocho horas por día. Hoy es lunes 12 de julio de 2027. Esto es todo lo que se sabe:

1. El servicio es **despachar los pedidos**. Un día común: hasta las 10 se cargan los pedidos en el programa de pedidos, que se usa por internet. A las 10 se imprime la lista del día. De 10 a 13 se etiquetan las botellas de esa lista. A las 13 sale la camioneta.
2. Los pedidos los carga `pedidos`, un **agente**: un programa que lee los mensajes de los clientes, decide qué pidieron y lo carga. Si no anda, Olga los carga a mano y el despacho sale dos horas más tarde.
3. Las etiquetas se imprimen en una sola computadora, que también guarda los números de lote. Sin etiqueta con su lote no sale ninguna botella.
4. La camioneta es de la fábrica y está paga.
5. Irupé dirige: firma los contratos y paga las facturas. Olga está a cargo de Ventas; Casimiro, de Producción; Dante, de Reparto. Nadie más decide gastos ni accesos.
6. La computadora de etiquetas la arregla un técnico externo, por horas. Entra desde afuera con la cuenta `tecnico`.

**Las listas de junio**

| Facturas | Cuentas |
| --- | --- |
| F1. Programa de pedidos, abono mensual | C1. `pedidos`, en el programa de pedidos |
| F2. Internet | C2. `tecnico`, en la computadora de etiquetas |
| F3. Técnico externo, 4 horas | |
| F4. «Hospedaje anual, se renueva el 30 de julio». Nadie recuerda para qué es | |
| F5. Café y agua para el personal | |

**Cuatro riesgos,** contados en horas de trabajo con el despacho parado, sin las medidas de la parte 3:

| Riesgo | Cuántas veces | Cuánto cuesta cada vez |
| --- | --- | --- |
| **A.** Se rompe la computadora de etiquetas | Registro de la fábrica, de 2023 a 2026: 2, 3, 2 y 4 veces por año | El técnico tarda de 4 a 6 horas en dejarla andando. Los lotes se pierden: después hay que volver a medirlos, de 4 a 6 horas más. Recién ahí se etiqueta |
| **B.** Se corta internet a la mañana y no entran los pedidos | Registro: de 10 a 14 veces por año | De 1 a 3 horas |
| **C.** «Nos pueden hackear» | En la fábrica nunca pasó. Una asociación siguió a 40 fábricas parecidas durante 5 años y juntó 10 casos: alguien consiguió la clave de un técnico, entró y borró los archivos | De 40 a 100 horas |
| **D.** El agente entiende mal un mensaje y carga un pedido equivocado | Registro: de 20 a 30 veces por año | De 3 a 4 horas: hay que rehacer la carga |

**Cuatro medidas**

- **M1.** Una segunda computadora, con las etiquetas y los lotes copiados todas las noches. Con ella, una rotura costaría de 1 a 2 horas. Ya está encargada y llega el 6 de septiembre.
- **M2.** Antes de cargar un pedido dudoso, el agente se lo muestra a Olga. Funciona desde abril. Olga estima que ahora hay de 6 a 8 pedidos equivocados por año, y que cada uno cuesta lo mismo que antes.
- **M3.** La cuenta `tecnico` está cerrada, y Casimiro la abre solo mientras dura un arreglo. Funciona desde junio. Nadie estimó cuánto baja.
- **M4.** Un seguro que paga las horas perdidas si alguien borra los archivos. Está contratado.

**Las reglas de aceptación de la fábrica**

- **R1.** Se mira el peor caso. Hasta 8 horas, acepta quien está a cargo del área. Más de 8 y hasta 40, solo Irupé. Más de 40, nadie: primero hay que bajarlo.
- **R2.** Se mira lo que queda hoy. Una medida que todavía no funciona no cuenta.
- **R3.** Las filas que salen de la misma causa se suman antes de mirar el límite.
- **R4.** Una aceptación dice el riesgo, lo que queda (cada cuánto y cuántas horas), la razón, quién acepta y qué día, hasta cuándo (una fecha, a seis meses como mucho) y qué obliga a mirarla antes.

**La hoja de Casimiro**

> Acepto dos riesgos de la computadora de etiquetas, que se rompe de 2 a 4 veces por año.
> **Uno:** no se puede imprimir, hasta 6 horas cada vez.
> **Dos:** hay que volver a medir los lotes, hasta 6 horas cada vez.
> Ninguno pasa de 8 horas. Además, con la computadora nueva van a quedar en 2.
> Los acepto porque alquilar otra computadora hasta entonces nos cuesta más que esperar.
> Vale hasta que llegue la computadora nueva.
> Casimiro, a cargo de Producción, lunes 5 de julio de 2027.

Las reglas de aceptación son de esta fábrica inventada. No son una ley ni una norma.

## Qué hay que hacer

Si te apoyás en algo que el caso no dice, aclaralo: «lo supongo», «puede» o «no se sabe».

Antes de empezar, anotá cuál de los cuatro riesgos atenderías primero. Es para vos: comparalo después con la parte 2.

**1. Qué sostiene el despacho.**

1. Dale a cada renglón de las listas (F1 a F5, C1 y C2) una de estas tres salidas: **va al inventario**; **no va**, con su razón; o **falta averiguar**, y ahí decí qué, a quién le preguntás y antes de qué fecha. Podés juntar renglones que hablen de lo mismo.
2. Nombrá dos cosas que el despacho necesita y que no tienen un renglón propio en las listas.
3. Mirá estas cinco: el programa de pedidos, internet, la computadora de etiquetas, el agente y la cuenta `tecnico`. Para cada una decí qué le pasa al despacho de **hoy** si falla a las 8:30 y si falla a las 10:30: **se detiene**, **sigue en parte** (con demora o con algo menos) o **sigue igual**.
4. Para las mismas cinco, proponé quién responde.

**2. Ordenar los riesgos.** Todavía sin las medidas.

1. Reescribí el riesgo C con una causa, un hecho y una consecuencia. El 31 de diciembre tiene que poder decirse si pasó o no.
2. Para los cuatro, calculá el mínimo y el máximo de horas por año, y el peor caso de una sola vez. Mostrá la cuenta.
3. Ordenalos por horas por año. Un riesgo va antes que otro solo si su mínimo es más grande que el máximo del otro. Si se pisan, escribí «no se sabe» y qué dato lo decidiría.
4. Ordenalos por el peor caso. ¿Qué ves en este orden que el otro escondía?

**3. Qué cambia y qué queda.**

1. Para cada medida decí qué riesgo toca y qué parte cambia: la causa, el hecho o la consecuencia. Decí también si hoy cuenta.
2. Escribí lo que queda **hoy** de los cuatro riesgos: veces por año, horas cada vez, horas por año y peor caso. Donde falte un número, decilo.
3. Volvé a ordenar por horas por año. ¿Qué cambió?

**4. La hoja de Casimiro.**

1. Decí por qué no vale. Nombrá todas las reglas que no cumple, cada una con el dato que lo muestra. Nombrá también algo que la hoja hace bien.
2. Escribí la aceptación que Irupé podría firmar hoy. Dejá su firma pendiente.
3. Dante propone: «El C pasa una vez cada muchos años y tenemos seguro. Que lo acepte Irupé». ¿Puede? Contestá con una regla y un dato, y proponé una medida que baje las **horas** de ese riesgo.

## Qué entregás

Un solo texto con las cuatro partes numeradas.

## Comprobá tu trabajo

Usá «Compará tu solución», más abajo en esta página. Alcanza sola: trae los resultados, una respuesta completa, otras que también sirven y qué hace falta para que cada objetivo quede en «logrado».

1. **Abrila con tu trabajo terminado:** contiene la solución. Si querés que un asistente lo revise, hacelo antes.
2. **Seguí objetivo por objetivo.** Compará tu trabajo con lo que pide cada uno, no con las palabras del ejemplo.
3. **Buscá en tu texto** la frase o la cuenta que muestra cada cosa.
4. **Si uno queda en «todavía no»,** corregí y volvé a comparar. No se promedia.

Está cumplido cuando **los cuatro objetivos quedan en «logrado»** y tenés, para cada uno, la frase o la cuenta tuya que lo muestra. Lo decidís vos.

**Para comprobar un dato:**

- **Una cuenta:** hacela de nuevo desde la tabla de los riesgos. Mínimo por mínimo y máximo por máximo.
- **Qué se frena:** seguí la línea 1 con el reloj en la mano.
- **Una regla:** leela entera. Algunas piden más de una cosa.

### Si querés una revisión de tu asistente

Es optativa. Te da pistas, y no decide si lo lograste ni aprueba el tramo. El texto para copiar está en «Pedile una revisión a tu asistente». Usalo antes de abrir la solución. Sirve uno gratuito.

- **Cuando te pida el trabajo,** pegá tus cuatro partes en un solo mensaje.
- **Por cada objetivo contesta** «logrado» o «todavía no», con la frase o la cuenta tuya que lo muestra. Si falta algo, te da una pista y no la solución. Corregí y volvé a pegar tu trabajo entero.
- **No decide por vos.** Si un «todavía no» discute tu decisión y no nombra algo que falta, no cuenta. Las sugerencias las tomás o no.

**Puede equivocarse**, también cuando suena seguro. No le creas sin mirar:

- **Buscá cada cita en tu texto.** Si la frase no está, o no dice eso, pedile que revise. Hacelo también cuando diga «logrado».
- **Si dice que un hecho no sale del caso,** buscá la línea vos.
- **Si discute una cuenta,** hacela de nuevo.
- **Si dice que una regla se cumple o no se cumple,** pedile el dato y leé la regla vos.
- Si no coincide con lo que dijo, vale lo que comprobaste. Mostráselo y pedile que revise. Que cambie de opinión solo porque insististe no prueba nada.
- Si inventa reglas, te escribe la respuesta o sigue confundido, empezá un chat nuevo o seguí sin él.

## Si te trabás

- **Todo te da «se detiene».** Fijate qué ya está hecho a esa hora. Volvé a la [lectura 1 de la clase 1](../../clases/01-que-sostiene-a-la-organizacion/lectura-1.md).
- **No sabés cuántas veces por año pasa el C.** Dividí los casos por todos los años que se miraron, sumando las 40 fábricas. Volvé a la [lectura 2 de la clase 2](../../clases/02-un-escenario-que-se-pueda-discutir/lectura-2.md).
- **Dos riesgos se pisan y querés elegir igual.** Escribí qué dato falta. Volvé a la [lectura 3 de la clase 2](../../clases/02-un-escenario-que-se-pueda-discutir/lectura-3.md).
- **No sabés qué parte cambia una medida.** Contestá las tres preguntas en orden. Volvé a la [lectura 1 de la clase 3](../../clases/03-tratar-y-aceptar/lectura-1.md).
- **La hoja te parece bien.** Recorrela con las cuatro reglas, una por vez. Volvé a la [lectura 2 de la clase 3](../../clases/03-tratar-y-aceptar/lectura-2.md).
- **Pasaron veinte minutos y no avanzás.** Dejalo y volvé otro día, o abrí «Compará tu solución» y leé solo la parte en la que te trabaste.

> **Fuente:** el caso, los números y las reglas son propios. Que un modelo puede presentar con seguridad algo falso está en [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), sección 2.2, en inglés.
