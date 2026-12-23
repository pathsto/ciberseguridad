# Cuándo llegó, cuántas veces y qué no prueba la señal (7 min)

## Dos horas en cada línea

Un registro viaja: se escribe en un equipo y se guarda en otro lugar. Por eso conviene tener dos horas:

- **`hora`**: cuándo pasó el hecho, según el equipo que lo anotó.
- **`hora_llegada`**: cuándo se guardó en el lugar donde vas a buscar.

La diferencia es la **demora**. Lo normal son segundos. Si un equipo pierde la conexión, guarda sus líneas y las manda juntas más tarde.

**Caso ficticio.** La notebook de un club de remo se queda sin internet el sábado a las 15:00. El domingo a las 10:00 vuelve y manda todo. El sábado a la noche alguien busca, no encuentra ni señales ni eventos de las 15 en adelante, y escribe «sin datos». Tenía razón. El domingo, la misma búsqueda encuentra seis ingresos.

Un hueco de hoy puede llenarse mañana. Por eso una respuesta lleva también **cuándo se buscó**.

## Líneas que llegan dos veces

Cuando se corta una conexión en el medio de un envío, el equipo puede mandar otra vez el mismo lote. Quedan líneas iguales, con la misma `hora` y otra `hora_llegada`. Si las contás todas, inflás el resultado.

Pero dos líneas iguales también pueden ser dos hechos en el mismo segundo. No se borra ninguna: se marca la segunda y se busca una pista. Con una señal por hora hay una muy buena:

| Qué se repite en esa hora | Lectura más razonable |
| --- | --- |
| Todas las líneas, **también la señal** | Se reenvió el lote: hay una sola señal por hora, así que dos no son dos hechos |
| Una línea suelta, y la señal está una vez | Queda en duda: pueden ser dos hechos iguales |

En el primer caso se cuenta una vez cada línea, y se dice. En el segundo se cuenta una y la otra se anota como dudosa.

## Qué no prueba la señal

La señal prueba que el programa que manda los registros funcionaba en ese momento, y que su línea llegó. No prueba:

- **que todo se anote.** Si nadie configuró el registro para guardar las lecturas de un archivo, hay señal y las lecturas no están;
- **que la hora entera esté completa.** Una señal por hora puede no notar un corte de diez minutos;
- **que nadie haya borrado una línea.** Quien controla el equipo puede tocar lo que se anota ahí.

Por eso la frase es «no hubo eventos **registrados**» y no «no pasó nada».

## Ahora vos

**Caso ficticio.** Una veterinaria pregunta: «¿Alguien abrió el armario de medicamentos anoche entre las 00:00 y las 04:00?». La cerradura anota cada apertura, con la tarjeta usada. Hay cuatro señales, a las 00, 01, 02 y 03. No hay aperturas. La última línea llegó con ocho segundos de demora.

Decidí la respuesta y escribila en una frase, con su motivo y con algo que no demuestra. La vas a necesitar en el chequeo.

> **Solo consulta:** que la hora del hecho puede ser distinta de la del registro está en «Event attributes», de [Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html), de OWASP, en inglés, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Paráfrasis; los casos son propios.

## Para llevarte

- Antes de buscar, mirá cuatro cosas: el campo, los equipos, el período y la llegada.
- Con señal y sin eventos, no hubo eventos registrados. Sin señal, no hay datos.
- Lo que falta no aparece solo: hay que comparar contra la lista de lo que tendría que estar.
- Una respuesta dice qué parte cubre, qué cuenta la sostiene y cuándo se buscó.
