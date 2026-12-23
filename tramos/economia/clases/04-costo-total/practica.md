**Ayuda permitida:** sin ayuda. Usá una hoja de cálculo, papel y las lecturas de esta clase. En la parte 1 abrís dos páginas, y para la de inglés vale un traductor. Escribí cada predicción antes de comprobarla.

# Treinta y seis meses (143 min)

**Caso ficticio.** Una cooperativa de apicultores guarda sus contraseñas en una planilla que todos copian. Quiere pasar a un gestor de contraseñas y tiene dos opciones. Tenés que decir cuál cuesta menos y hasta cuándo vale tu respuesta.

Podés cortar al final de la parte 4 y seguir otro día. Guardá la hoja, la ficha y tus predicciones.

## La ficha

| | Programa libre, en un servidor alquilado | Servicio contratado |
| --- | --- | --- |
| Instalar, una vez | 80 horas: 60 para dejarlo andando y 20 para aprender a administrarlo | 20 horas: 8 para configurarlo y 12 para aprender a administrarlo |
| Se paga por mes | 40 de servidor | 180 los primeros 12 meses; desde el mes 13, 260 |
| Mantener, por mes | 14 horas | 3 horas |
| Retirarlo, una vez | 10 horas | 40 horas |

1. Cada hora de trabajo vale 18 pesos.
2. Los montos están en pesos de enero. También los 260: son lo que va a costar desde el mes 13, dicho en pesos de enero.
3. Se instala antes del mes 1 y se retira después del último. Solo se paga cuota o servidor por los meses de uso.
4. Las dos opciones hacen el mismo trabajo y, para este ejercicio, protegen igual. En un caso real habría que comprobarlo aparte.
5. Las 25 personas que lo van a usar necesitan una hora de explicación, con cualquiera de los dos.
6. No hay otros costos.

## 1. Una lista y tres definiciones (22 min)

**La lista.** Abrí [Coste total de propiedad](https://es.wikipedia.org/wiki/Coste_total_de_propiedad), en Wikipedia, y leé «Análisis». La página avisa que le faltan referencias: usala como recordatorio, no como prueba.

1. Anotá cinco conceptos de la lista que no aparecerían en una página de precios.
2. ¿Cuáles de esos cinco están en la ficha y cuáles no? Elegí uno que falte y escribí a quién se lo preguntarías.

**Las definiciones.** Abrí [The Green Book 2026](https://www.gov.uk/government/publications/the-green-book--2/the-green-book-2026), en inglés, y buscá en la página «Capital costs:». Leé las tres definiciones que aparecen juntas: *capital costs*, *operating costs* y *maintenance costs*. Hablan de costos sociales, los que caen sobre cualquiera. Acá usamos la misma división para lo que paga la cooperativa.

3. Escribí cada definición con tus palabras, en una línea.
4. Clasificá estos tres renglones del programa libre: las 60 horas para dejarlo andando, los 40 de servidor y las 14 horas por mes.
5. Ubicá los cinco momentos de la lectura 1 en esas definiciones. ¿Cuál no entra en ninguna de las tres?

**Si una página no abre,** anotalo y seguí con esto. De la lista: migración de datos, soporte técnico, copias de seguridad, auditorías, seguros, capacitación, caídas del sistema, reemplazo o desmantelamiento. De las definiciones: costos de capital, los del comienzo; de operación, los de tenerlo funcionando; de mantenimiento, los que hacen falta para que siga funcionando y dando beneficios.

## 2. Antes de la cuenta (6 min)

Sin calcular, escribí:

1. qué opción creés que cuesta menos a 36 meses y cuál a 12;
2. cuántas horas de mantenimiento por mes tendría que pedir el programa libre para que tu respuesta de 36 meses se diera vuelta.

No lo cambies después.

## 3. La hoja (28 min)

Primero, los datos que vas a cambiar más adelante. Van una sola vez, arriba:

| | A | B |
| --- | --- | --- |
| 1 | Meses del primer año | 12 |
| 2 | Meses después del primer año | 24 |
| 3 | Valor de la hora | 18 |
| 4 | Horas de mantenimiento por mes, programa libre | 14 |

Más abajo, armá una tabla para cada opción, **con un renglón por concepto**. Para el programa libre: dejarlo andando, aprender, servidor, mantenimiento, retirarlo y total. Para el servicio: configurarlo, aprender, cuota del primer año, cuota desde el mes 13, mantenimiento, salir y total. Al lado de cada total, dos columnas más: moneda y fecha del precio.

Estas son dos de las fórmulas:

```text
Dejarlo andando:              =60*B3
Mantenimiento del libre:      =B4*B3*(B1+B2)
```

Escribí las demás. Donde haga falta un dato de arriba, usá su celda y no el número. Para el total alcanza con sumar las celdas con `+`.

Dejá afuera la explicación a las 25 personas, y anotá en la hoja por qué se puede.

**Comprobá cada total por otro camino,** en papel: lo que se paga una vez, más lo que se repite. En el servicio, separá los primeros 12 meses de los 24 siguientes. Si no coincide con la hoja, compará renglón por renglón. Lo más común es olvidar multiplicar por el valor de la hora o cobrar los 260 desde el mes 1.

## 4. Qué se ve y qué no (12 min)

1. ¿Qué opción cuesta menos a 36 meses y por cuánto? Compará con tu predicción.
2. Para cada opción, ¿qué parte del total llega en una factura de afuera y qué parte son horas propias?
3. Alguien compara solo las facturas. ¿Qué elegiría y cuánto creería que ahorra?
4. Para pedir el dinero y las horas de la opción elegida, ¿qué hay que volver a sumar?

**Para retomar:** guardá la hoja con los 36 meses y anotá los dos totales. Después seguís con la misma hoja.

## 5. Doce meses (15 min)

1. Predecí qué renglones cambian y cuáles quedan igual.
2. Poné 0 en B2. Anotá los dos totales y la diferencia.
3. Dividí por tres cada total de 36 meses. ¿Por qué no da lo mismo?
4. Desde el mes 13, ¿cuánto cuesta por mes cada opción? ¿Qué le pasa a la diferencia cuando el plazo se alarga?
5. Si todo siguiera igual después del mes 36, ¿desde qué mes de uso costaría menos la otra opción?

## 6. El valor límite (22 min)

Volvé a poner 24 en B2.

1. Calculá en papel con cuántas horas mensuales de mantenimiento el programa libre costaría lo mismo que el servicio.
2. **Comprobalo:** escribí esa cuenta en B4, como fórmula y sin redondear. Los dos totales tienen que quedar iguales. Si no, revisá si sacaste del programa libre solo el mantenimiento y dejaste todo lo demás.
3. Repetí los dos pasos para 12 meses.
4. Volvé a 36 meses y a 14 horas. Buscá otro valor límite: ¿qué cuota desde el mes 13 haría empatar las dos opciones?
5. Completá la frase: «Para 36 meses conviene… mientras…». Después escribí qué medirías antes de firmar, y cómo.

## 7. Dos precios, dos fechas (13 min)

La cooperativa también quiere comprar unas llaves de seguridad, aparatos chicos que confirman quién entra a una cuenta. Se pagan una sola vez, las dos ofertas traen lo mismo y no hay otros costos. La compra se hace en agosto.

- **Oferta X:** 1000 pesos. Es una cotización de marzo.
- **Oferta Y:** 1100 pesos. Es una cotización de agosto.

Un índice de precios inventado marca 100 en marzo y 125 en agosto.

1. Pasá la oferta X a pesos de agosto.
2. ¿Qué queda mal en la frase «X es 100 pesos más barata»?
3. ¿Alcanza con tu cuenta para elegir Y? Decí qué harías antes de comprar.
4. Volvé a la línea 2 de la ficha. Si el contrato dijera «180 pesos por mes, fijos, sin ningún ajuste» y hubiera inflación, ¿las doce cuotas costarían más o menos que 2160 pesos de enero?

## 8. El archivo de fotos, sin guía (25 min)

**Caso ficticio.** El archivo de fotos de un pueblo va a guardar copias de sus imágenes durante 24 meses. Después pasa todo a la biblioteca regional, que ya tiene su propio sistema. Cada hora de trabajo vale 20 pesos, todos los montos están en pesos de mayo y no hay otros costos.

- **Servicio A:** 90 pesos por mes. Instalarlo lleva 10 horas y mantenerlo, 2 por mes. Para llevarse las fotos cobra 1200 pesos, y el traspaso ocupa 20 horas.
- **Servicio B:** 130 pesos por mes. Instalarlo lleva 25 horas y mantenerlo, 1 por mes. Llevarse las fotos no se cobra, y el traspaso ocupa 5 horas.

Con cualquiera de los dos hay que mirar una vez por mes que las copias se puedan abrir. Lleva una hora, aparte del mantenimiento.

Alguien escribió:

> «A es más barato por mes y se instala en menos de la mitad del tiempo. Conviene A. De irnos hablamos dentro de dos años».

Decidí y contestale con tus cuentas. Incluí la frase «conviene… mientras…» con un valor límite, la comprobación de ese valor y una cosa que preguntarías antes de firmar.

Antes de abrir la solución, anotá qué número de tu cuenta te deja más dudas.
