**Ayuda permitida:** sin ayuda. Usá una hoja de cálculo, o papel y calculadora, y las lecturas de esta clase. En la parte 1 abrís tres páginas. Escribí cada respuesta antes de comprobarla.

# Doce casos y una jornada (134 min)

**Caso ficticio.** La mesa de seguridad de una distribuidora de telas tiene hoy doce casos y una jornada de 480 minutos. No entran todos. Vas a armar la jornada tres veces, cada una como la haría alguien que solo quiere quedar bien con la regla que le toca. Después vas a escribir tu propia regla y a buscarle la trampa.

Podés cortar al final de la parte 4 y seguir otro día. Guardá la hoja, las tres jornadas y tus predicciones.

## La ficha

| Caso | Minutos | Daño que evita atenderlo hoy |
| --- | --- | --- |
| **A.** Ordenar los permisos de una carpeta compartida | 110 | 110 |
| **B.** Cortar un enlace público a una lista de precios | 15 | 90 |
| **C.** Corregir una falla conocida en el servidor de pedidos | 200 | 1000 |
| **D.** Cerrar un aviso repetido del antivirus | 35 | 30 |
| **E.** Quitarle el acceso a un proveedor que ya no trabaja ahí | 85 | 510 |
| **F.** Revisar ingresos raros a una cuenta de Finanzas | 170 | 680 |
| **G.** Contestar si un correo de promoción es falso | 25 | 20 |
| **H.** Aislar una computadora que se conecta con un sitio desconocido | 130 | 910 |
| **I.** Configurar el segundo factor de un puesto nuevo | 60 | 60 |
| **J.** Cambiar una contraseña que quedó publicada | 50 | 400 |
| **K.** Actualizar el equipo de la recepción | 150 | 300 |
| **L.** Bajar el ruido de las alertas de un equipo de prueba | 100 | 50 |

1. El daño es lo que se pierde si el caso no se atiende hoy. Los montos son inventados y van sin moneda.
2. Cada caso se atiende entero o no se toca. El orden dentro del día no cambia nada y no hay pausas.
3. El daño de cada caso lo estimó otra área antes de empezar el día. Para este ejercicio, los números son exactos y se suman.
4. En las tres jornadas de la parte 3, cerrar un caso quiere decir resolverlo.

## 1. Tres lecturas cortas (25 min)

Leé cada texto y contestá con tus palabras.

**[Ley de Goodhart](https://es.wikipedia.org/wiki/Ley_de_Goodhart), en Wikipedia.** Leé la introducción.

1. ¿Qué pierde una medida cuando se convierte en objetivo? Decilo con el ejemplo de los avisos de la cadena de viveros.

**[Sección 6.10 de La Economía 1.0](https://books.core-econ.org/the-economy-v1/book/es/text/06.html#610-principales-y-agentes-interacciones-con-base-en-contratos-incompletos), de CORE.** Leela entera. Donde dice «principal», leé «quien encarga»; donde dice «agente», «quien actúa por encargo». El comienzo nombra a María y su empleador, de secciones anteriores: no hace falta conocerlos.

2. Resolvé la primera parte del ejercicio 6.10, la del guarda de seguridad: ¿quién encarga, quién actúa y qué parte del trabajo no se puede ver o comprobar?
3. Inventá una medida para premiar a ese guarda y escribí cómo quedaría bien sin cuidar mejor.

**[«Motivation for Error Budgets»](https://sre.google/sre-book/embracing-risk/#xref_risk-management_unreliability-budgets), en Site Reliability Engineering, en inglés.** Está cerca del final del capítulo. Leé hasta «Benefits», incluido.

4. ¿Con qué se evalúa a cada equipo y hacia dónde lo empuja?
5. ¿Quién mide y qué pasa cuando el presupuesto de errores se gasta?

**Si una página no abre, o si no leés inglés,** anotalo y usá este resumen. Goodhart: cuando un indicador pasa a ser el objetivo de una política, pierde la información que lo hacía servir como indicador. CORE: quien encarga quiere que la otra parte haga algo; a esa parte no le conviene hacerlo, y la acción no se ve o no se puede probar, así que un contrato no alcanza para asegurarla. En el ejercicio, una compañía contrata a un guarda para que proteja sus instalaciones de noche. Site Reliability Engineering: al equipo que desarrolla el producto se lo evalúa por la velocidad y al que cuida el servicio, por que el servicio sea confiable. Acuerdan cuánto puede fallar por trimestre. El monitoreo mide cuánto falló. Mientras queda margen se publican cambios; cuando se gasta, se frenan por un tiempo.

## 2. Tres predicciones (8 min)

Estas son las reglas. En cada una, la persona cobra un premio si queda mejor que las demás:

- **Regla 1:** más casos cerrados.
- **Regla 2:** menor duración promedio de los casos cerrados, con un mínimo de seis cerrados.
- **Regla 3:** más daño evitado.

Sin hacer cuentas, escribí para cada una:

- qué casos va a elegir primero alguien que solo mira esa regla;
- si va a tocar el caso C, el de mayor daño;
- cuál de las tres jornadas va a dejar más casos abiertos y cuál, más daño sin evitar.

No lo cambies después.

## 3. Tres jornadas (31 min)

En la hoja, poné los doce casos en las filas 2 a 13: la letra en la columna A, los minutos en la B y el daño en la C. Usá las columnas D, E y F para las tres jornadas: escribí 1 si el caso se cierra y 0 si no.

Para la primera jornada, estas fórmulas dan los minutos, los casos cerrados y el daño evitado:

```text
=SUMAPRODUCTO(B2:B13*D2:D13)
=SUMA(D2:D13)
=SUMAPRODUCTO(C2:C13*D2:D13)
```

`SUMAPRODUCTO` multiplica fila por fila y suma los resultados: solo cuentan los casos con un 1. Si tu programa está en inglés, se llaman `SUMPRODUCT` y `SUM`. Para las otras dos jornadas, cambiá la D por E o por F. La duración promedio es minutos dividido por casos cerrados.

1. **Jornada 1.** La mayor cantidad de casos que entra en 480 minutos.
2. **Jornada 2.** El promedio más bajo, con seis casos o más. Anotá cuántos minutos sobran y qué pasaría con el promedio si se usaran. ¿Qué cerraría esta persona si no hubiera mínimo?
3. **Jornada 3.** El mayor daño evitado. Agregá una columna con el daño por minuto y usá el orden de la segunda lectura.

**Comprobá cada jornada:**

- los minutos no pasan de 480;
- en la 1, si cambiás uno de los casos cerrados por uno abierto, ya no entra;
- en la 2, si cambiás uno por otro abierto, o si sumás otro, el promedio sube;
- en la 3, siguiendo el orden sin saltear ninguno, los minutos dan justo 480. Si no te dan justo, revisá las divisiones.

## 4. Lo que queda sin atender (15 min)

Completá la tabla:

| | Jornada 1 | Jornada 2 | Jornada 3 |
| --- | --- | --- | --- |
| Casos cerrados | | | |
| Minutos usados | | | |
| Duración promedio | | | |
| Daño evitado | | | |
| Casos sin atender | | | |
| Daño sin evitar | | | |
| Caso abierto de mayor daño | | | |

**Comprobala:** en cada columna, los casos cerrados más los que quedan dan 12, y el daño evitado más el que queda da 4160.

Contestá:

1. ¿Qué jornada deja más casos abiertos? ¿Y más daño? ¿Coincide con tus predicciones?
2. Alguien ve la jornada 1 y escribe: «Esta persona no sabe distinguir lo importante. Hay que reemplazarla». Contestale con dos números de la tabla y una línea sobre la regla. Decí también qué **no** sabés de esa persona.
3. ¿Qué queda sin atender aun con la mejor de las tres? ¿Se arregla con otra regla?

## 5. Tu regla y su trampa (30 min)

Quien encarga no está conforme con ninguna de las tres y te pide otra.

1. **Escribí tu regla** en una frase: qué se cuenta y qué número es mejor. Se tiene que poder calcular con la hoja. No vale repetir una de las tres ni darla vuelta. Ideas para empezar: puntos según el daño, casos por encima de cierto daño, una lista que va primero.
2. **Calculala en la jornada 3**, la que más daño evita. Ese es tu punto de comparación.
3. **Buscale la trampa.** Usá la columna G para una jornada que quede **mejor** que la 3 con tu regla y **no evite más daño**. Podés:
   - elegir otros casos que entren en 480 minutos;
   - cerrar sin resolver: lleva 5 minutos, cuenta como cerrado y no evita nada;
   - partir un caso en dos: cada parte se anota como un caso y entre las dos suman los mismos minutos y el mismo daño;
   - cambiar una anotación, si tu regla depende de algo que escribe quien atiende.
4. **Elegí una segunda medida** y calculala en la jornada 3 y en la de la trampa. Tiene que empeorar en la segunda. Decí quién la anota.
5. **Escribí la regla corregida:** las dos medidas juntas y qué se hace si una mejora y la otra empeora.

Si cerrás sin resolver o cambiás una anotación, agregá una columna con lo que **se anota** y otra con lo que **pasó**. El daño evitado se cuenta siempre con lo que pasó.

**Comprobá la trampa:** los minutos no pasan de 480, tu medida mejora y el daño evitado no pasa de 2910.

**Si no encontrás ninguna trampa,** anotá lo que probaste y hacé los pasos 2 a 5 con esta regla: «3 puntos por cada caso que evita 500 o más y 1 punto por cada uno de los demás; gana quien suma más puntos». En esa hay una eligiendo casos.

## 6. Dos personas difíciles, sin guía (25 min)

**Caso ficticio.** Un club náutico tiene un sistema de reservas. Esto es todo lo que pasó en junio con sus actualizaciones:

1. Cada actualización corta el sistema 10 minutos. El fabricante marca algunas como urgentes, porque corrigen fallas graves de seguridad.
2. Nerea las prepara y las instala. Preparar una común le lleva 1 hora; una urgente, 4. Cobra un premio si el mes cierra con 8 o más instaladas.
3. Fabio cuida que el sistema ande y puede rechazar cualquier fecha. Cobra un premio si en el mes el sistema no se corta más de 30 minutos en total.
4. Del 1 al 10 no había ninguna actualización para instalar.
5. El 11, el fabricante publica nueve: siete comunes y dos urgentes.
6. Del 12 al 20, Nerea prepara las siete comunes y pide fecha para cada una. Fabio aprueba tres, que se instalan, y rechaza cuatro.
7. El 23, Nerea pide fecha para las dos urgentes. Fabio rechaza las dos.
8. El 30 hay tres instaladas, 30 minutos de corte y dos urgentes sin instalar. Nerea se queda sin premio y Fabio lo cobra.

La dirección escribe:

> «Nerea no instaló nada en los primeros diez días y dejó lo urgente para el final. Fabio aprueba tres y después rechaza todo, porque es caprichoso. Hay que reemplazar a los dos».

Escribí una respuesta para la dirección: qué cambiarías, en qué orden y por qué. Mostrá con líneas del registro qué se podía prever por la forma de medirlos, qué tiene otra explicación y qué no se sabe. Tu propuesta tiene que traer su trampa, lo que la mostraría y un resultado de julio que te haría pensar que te equivocaste.

Antes de abrir la solución, anotá qué parte de tu respuesta te deja más dudas.
