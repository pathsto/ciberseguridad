# Una resolución de referencia

Las salidas son del laboratorio, y `probar.sh` comprueba que sigan saliendo iguales. Tus consultas pueden ser distintas: importa que den la misma cuenta.

## 1. Partir de las preguntas

- **Con qué empieza.** Con las preguntas: el título del paso A termina en «What questions do you need to answer?».
- **Quién vio un documento.** Propone el registro del lugar donde se guardan los documentos, y los de la base o la aplicación si son datos sensibles.
- **Las dos formas del paso D.** Un aviso automático cuando los mensajes dejan de llegar («alerting when log messages stop arriving centrally») o, si no se puede, un evento de prueba («a test event») y comprobar que se guardó. Nuestra señal por hora junta las dos ideas.

## 2. Antes de contar

Las que se pueden decidir en parte solo con la ficha son la **1** y la **5**. En la 1, ninguna fuente anota lo que leen las personas. En la 5, el registro de la base empieza el miércoles, y la pregunta, el lunes.

Las preguntas 2 y 3 solo pueden tener respuestas distintas si en uno de los dos días faltan datos o si hubo ingresos. La ficha no lo dice: hay que contar.

**Predecir mal acá está bien.** Lo que importa es haber escrito qué cuenta te haría cambiar.

## 3. Lo que tendría que estar

1. Salen siete filas y se esperaban ocho. No son 168: `catalogo` en `base`, con 120, que son las cinco jornadas desde el miércoles; `router`, con 169; y `archivos`, con 163.
2. Falta `bibliobus`, en `ingresos`. La primera consulta agrupa filas que existen, y de `bibliobus` no hay ninguna.
3. La consulta completa:

   ```sql
   SELECT e.fuente, e.equipo, h.hora,
          COUNT(CASE WHEN v.accion = 'señal' THEN 1 END) AS senales,
          COUNT(CASE WHEN v.accion <> 'señal' THEN 1 END) AS eventos
   FROM esperados AS e
   JOIN horas AS h ON h.hora >= e.desde
   LEFT JOIN eventos AS v ON v.fuente = e.fuente AND v.equipo = e.equipo
                         AND substr(v.hora, 1, 13) = h.hora
                         AND v.repite IS NULL
   GROUP BY e.fuente, e.equipo, h.hora
   HAVING senales = 0 AND e.equipo <> 'bibliobus'
   ORDER BY e.fuente, e.equipo, h.hora;
   ```

   Las cinco horas son las del jueves 12, de 02:00 a 07:00, en `archivos`. Si en el primer lugar ponés la primera hora de la semana, salen además las 48 de `base` del lunes y el martes. Tampoco hay datos de esas horas, pero no es una falla: el registro todavía no existía.
4. `HAVING senales > 0 AND eventos = 0 AND e.equipo = 'archivos'` da las cinco del miércoles 11, de 02:00 a 07:00.
5. Sin señales, los dos tramos serían idénticos: cinco horas sin una sola línea. Con señales, del miércoles se sabe que no hubo ingresos registrados, y del jueves no se sabe nada.

Que el miércoles `copias` no haya entrado también es un hallazgo: hay cinco copias que no se hicieron o no se anotaron. El registro no dice por qué.

**Lo que esto no demuestra:** la causa de ninguno de los dos huecos.

## 4. Lo que llegó tarde y lo que llegó dos veces

- **Tarde.** Las líneas de `puesto-2` del viernes 13, de 14:00 a 18:00, llegaron el sábado 14 a las 09:30. Una consulta posible:

  ```sql
  SELECT substr(hora, 1, 13) AS hora_reloj, COUNT(*) AS lineas,
         MIN(hora_llegada) AS primera, MAX(hora_llegada) AS ultima
  FROM eventos
  WHERE repite IS NULL
    AND (julianday(hora_llegada) - julianday(hora)) * 24 > 2
  GROUP BY hora_reloj;
  ```

- **El viernes a las 18:30** habrían aparecido cuatro filas más: `puesto-2`, de 14 a 17. La respuesta correcta ese día era «no hay datos de `puesto-2` desde las 14:00». Quien hubiera escrito «no hubo ingresos» se equivocaba: había tres, y un `sudo`.
- **Repetido.** Cinco líneas de `router`, del viernes a las 15. Las cinco tienen su primera copia, llegaron juntas a las 16:20 y una es la **señal**. Como hay una sola por hora, no son hechos nuevos: es el lote de esa hora, mandado otra vez. Es la razón de las 169 señales.

Los cinco renglones de `respuestas.txt`:

```text
nunca ingresos bibliobus
sin-datos ingresos archivos 2026-11-12T02 2026-11-12T07
tranquilas ingresos archivos 2026-11-11T02 2026-11-11T07
tarde ingresos puesto-2 2026-11-13T14 2026-11-13T18
repetido flujos router 2026-11-13T15 5
```

## 5. Las seis respuestas

| | Respuesta | La cuenta que la sostiene | Qué no demuestra |
| --- | --- | --- | --- |
| 1 | **En parte:** solo lo que leyó el agente. `asistente-catalogo` lo leyó dos veces, a las 13:04 y a las 17:41, a pedido de `irene` | En `agente`, 24 señales el martes y 2 eventos con ese archivo. Ninguna otra fuente anota lecturas | Que nadie más lo haya leído. Una persona que entró a `archivos` ese día pudo hacerlo |
| 2 | **Se puede:** no hubo ingresos registrados | En `ingresos` y `archivos`, 5 señales y 0 eventos en esas cinco horas | Por qué `copias` no entró, ni que el registro no se haya alterado |
| 3 | **No se puede:** no hay datos | La misma cuenta, el jueves, da 0 señales y 0 eventos | Que no haya entrado nadie, ni que haya pasado algo malo |
| 4 | **En parte:** `puesto-1` y `puesto-2`. `tomas`, dos veces en `puesto-1`; `rocio`, una en `puesto-2` | 168 señales en cada uno y 3 eventos con `sudo`. De `bibliobus`, ninguna línea | Que en `bibliobus` no se haya usado |
| 5 | **En parte:** del miércoles al jueves. `mostrador`, el miércoles a las 14:20, y `asistente-catalogo`, el jueves a las 13:05, a pedido de `tomas` | En `base`, 48 señales esos dos días y 2 eventos con esa ficha. El lunes y el martes, ninguna | Que antes no haya cambiado, ni qué persona usó `mostrador`, que es compartida |
| 6 | **Se puede:** 7 conexiones | 24 señales sin contar la repetida. Hay 9 líneas con ese destino y 2 repiten una anterior | Qué equipo las abrió ni para qué |

**Las dudas más comunes:**

- **En la 1, contestar «no se puede».** Hay una parte que sí: la del agente está completa ese día.
- **En la 2, contestar «no se puede» porque dio cero.** La señal estuvo las cinco horas. Cero es la respuesta.
- **En la 3, suponer que `copias` entró porque entra siempre.** Es razonable, y no está registrado. `flujos` tampoco ayuda: anota lo que sale a internet, no quién entra a `archivos`.
- **En la 4, olvidarse de `rocio`.** Su línea llegó el sábado. El viernes a la tarde no se veía.
- **En la 6, contar 9.** Dos llegaron con el lote repetido. Si escribiste 7 y aclaraste que había otras dos repetidas, mejor todavía.

## 6. Otra semana

La ronda 3 se resuelve así. En las otras cambian los datos: si `check.sh` dice «Otra semana: todo coincide», está bien.

```text
nunca ingresos puesto-1
sin-datos ingresos archivos 2026-11-12T16 2026-11-12T22
tranquilas ingresos archivos 2026-11-11T16 2026-11-11T18
tarde ninguno
repetido flujos router 2026-11-15T14 2
```

- `puesto-1` no mandó nunca nada, así que es el nombre que va en el `HAVING`, en lugar de `bibliobus`.
- El hueco del jueves cae de tarde, con la biblioteca abierta. No por eso es distinto: no hay señal, no hay datos.
- Nada llegó con más de dos horas de demora. Que una consulta no encuentre el problema también es un resultado.

## 7. La noche del refugio

- **Puerta 1: se puede.** 6 señales de 6 y dos aperturas, las dos con la tarjeta T-07.
- **Puerta 2 a las 23:30: no se puede.** Falta la señal de las 23. La apertura de las 22:40 no dice nada de una hora después.
- **Fotos: en parte.** En `fotos` no hubo descargas registradas: 6 señales y 0 eventos. De `fotos-viejo` no hay datos, en esa noche ni en toda la semana.
- **Movimientos: se puede. Fueron 2:** 20:14 y 22:41. El lote de las 22 llegó dos veces, y se nota en que también se repite la señal. Por eso hay 7 señales en seis horas.

**El resumen, frase por frase:**

| Decía | Queda |
| --- | --- |
| «Noche tranquila» | Se saca: hay horas y un servidor sin datos |
| «A las 23:30 nadie abrió la puerta 2» | «De la puerta 2 no hay datos entre las 23:00 y las 01:00» |
| «No se descargaron fotos» | «En `fotos` no hubo descargas registradas. De `fotos-viejo` no hay datos» |
| «Hubo tres movimientos» | «El sensor anotó dos movimientos; el lote de las 22 llegó dos veces» |
| «Bruno entró dos veces» | «La tarjeta T-07 abrió la puerta 1 a las 21:10 y a las 21:25» |

**El primer arreglo**, por ejemplo: que `fotos-viejo` empiece a mandar, porque hace toda la semana que no se sabe nada de él. También está bien un aviso cuando falte una señal, que habría mostrado lo de `lector-2` esa misma noche. Lo que importa es que digas a qué pregunta ayuda.
