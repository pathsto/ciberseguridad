# Solución: la semana número 15

Las salidas son reales: laboratorio de esta clase, 23 de diciembre de 2026, Python 3.14.3 con SQLite 3.53.4 en macOS. Tu trabajo puede tener otras consultas y otras palabras.

## 1. El recorrido

| Parte de DE.AE | Qué pide, resumido | Dónde se hace acá |
| --- | --- | --- |
| 02 | Analizar eventos para entender qué actividad hay detrás | Reglas e investigación |
| 03 | Relacionar información de varias fuentes | Unión, reglas y línea de tiempo |
| 04 | Estimar impacto y alcance | Cola y nota |
| 06 | Que la información llegue a quien está autorizado | Alertas y nota |
| 07 | Sumar información de amenazas y contexto | Cola e investigación: permisos, destinos, identidades |
| 08 | Declarar un incidente cuando se cumplen criterios | Nota |

**Revisar las fuentes** no es un pedido directo de ninguna: DE.AE supone que los datos llegan. La parte que no se puede hacer entera es la 07: hay contexto propio y ninguna información sobre amenazas. Otra distribución vale si la podés justificar.

## 2. Qué hay y de quién es

**Contar filas no alcanza.** Con esta consulta, las trece fuentes tienen 168 señales, que es 24 × 7. Una tiene 163 horas:

```sql
SELECT s.fuente, s.equipo, COUNT(e.id) AS filas, COUNT(DISTINCT substr(e.hora, 1, 13)) AS horas
FROM esperadas AS s
LEFT JOIN eventos AS e ON e.fuente = s.fuente AND e.equipo = s.equipo AND e.accion = 'señal'
GROUP BY s.fuente, s.equipo
HAVING horas < 168;
```

```text
fuente  equipo    filas  horas
------  --------  -----  -----
flujos  puesto-1  168    163
(1 fila)
```

Hay cinco señales repetidas que tapan cinco que faltan: las del jueves 26, de 16 a 20. En `fuentes.csv`:

```text
flujos,puesto-1,2027-08-26T16:00:00Z,2027-08-26T21:00:00Z
```

**Llegó tarde, y está completa:** `flujos` de `agentes`, el jueves de 8 a 13. Seis señales y una conexión llegaron después de las 16. Hoy se ven; el jueves al mediodía, no.

**La unión:**

```sql
SELECT e.id, i.identidad
FROM eventos AS e
LEFT JOIN identidades AS i
  ON i.fuente = e.fuente
 AND i.nombre = COALESCE(e.actor, e.origen)
 AND e.hora >= i.desde
 AND (i.hasta IS NULL OR e.hora < i.hasta)
WHERE e.accion <> 'señal';
```

Salen 362 filas, una por evento. Uno queda sin identidad: un ingreso fallido de `practicante`, un nombre que no está en la tabla. Sin las fechas, los eventos de `donaciones` salen dos veces, porque esa cuenta pasó de Tomás a Rocío el miércoles 25 a las 12:00. Sin `hasta IS NULL`, se pierde todo lo vigente.

## 3. De las alertas a una cola

```text
id                regla  salida  hora                  equipo    actor      origen     objeto
----------------  -----  ------  --------------------  --------  ---------  ---------  ---------------
ingresos.log:258  R1     avisa   2027-08-24T12:26:38Z  archivos  tomas      10.4.1.23  -
ingresos.log:447  R1     avisa   2027-08-25T14:16:51Z  catalogo  rocio      10.4.1.22  -
flujos.csv:352    R3     avisa   2027-08-25T14:22:55Z  puesto-2  -          10.4.1.22  carnets.example
ingresos.log:626  R1     avisa   2027-08-26T15:12:26Z  catalogo  tomas      10.4.1.21  -
ingresos.log:811  R1     dudoso  2027-08-27T18:08:57Z  archivos  mostrador  10.4.1.21  -
(5 filas)
```

Son cinco alertas y cuatro casos: `ingresos.log:447` y `flujos.csv:352` comparten la dirección y están a seis minutos. Las dos de `tomas` no van juntas: son de días, equipos y direcciones distintos. Y todas las pruebas pasan, aunque una regla falla.

Un orden posible, con el criterio «qué está en juego, qué tan firme es, si esperar empeora»:

```text
1,tomas en catalogo,ingresos.log:626,"catalogo guarda los datos de socios; entró desde el puesto de otra persona"
2,rocio en catalogo,ingresos.log:447 flujos.csv:352,"los mismos datos y dos reglas; desde su propio puesto"
3,tomas en archivos,ingresos.log:258,"desde su puesto; hay que ver qué hizo después"
4,mostrador en archivos,ingresos.log:811,"dudoso, y nadie sabe quién usaba la cuenta"
```

Poner primero el de Rocío también se puede defender: son dos reglas sobre datos de socios. En ese caso, el problema real esperó lo que tardaste en cerrarlo.

## 4. Investigar

**`tomas` en `catalogo`: problema real.** Lo que hizo esa cuenta y esa dirección alrededor de la alerta, sin los fallos:

```text
id                hora                  equipo    accion    actor  objeto                   origen
----------------  --------------------  --------  --------  -----  -----------------------  ---------
ingresos.log:626  2027-08-26T15:12:26Z  catalogo  ingreso   tomas  -                        10.4.1.21
base.csv:113      2027-08-26T15:17:47Z  catalogo  exportar  tluna  socios                   10.4.1.21
flujos.csv:493    2027-08-26T15:19:37Z  puesto-1  conexión  -      encuestas.example        10.4.1.21
ingresos.log:627  2027-08-26T15:19:46Z  catalogo  salida    tomas  -                        10.4.1.21
flujos.csv:494    2027-08-26T15:45:47Z  puesto-1  conexión  -      actualizaciones.example  10.4.1.21
(5 filas)
```

| Explicación | Qué la contradice |
| --- | --- |
| Tenía permiso para exportar | `P-48` coincide en la identidad, la acción, el objeto, el destino y el horario. Es para `archivos`, y esto fue en `catalogo`. Ningún otro permiso nombra a Tomás |
| Se equivocó de clave y siguió trabajando como siempre | Entró desde 10.4.1.21, donde trabajan Irene y la cuenta compartida. En los días anteriores no hay ningún ingreso suyo a `catalogo` desde otra dirección que la de su puesto |
| Alguien usó la cuenta de Tomás | Nada la contradice. Tampoco está probada |
| Tomás lo hizo desde otro escritorio, creyendo que `P-48` le alcanzaba | Nada la contradice. Se le pregunta |

Quedan dos en pie. **La salida no depende de cuál sea:** los datos se exportaron y ningún permiso lo cubre. Por eso es un problema real, y no se escribe quién fue.

```text
tomas en catalogo,problema real,ninguno,sí,ingresos.log:626 base.csv:113 flujos.csv:493
```

**`rocio` en `catalogo`: actividad permitida.** `P-75` cubre todo: identidad, equipo, exportar, `socios`, `carnets.example` y la hora. No explica por qué falló diez veces la clave: eso se le pregunta, sin demorar el cierre.

```text
rocio en catalogo,actividad permitida,P-75,no,ingresos.log:447 base.csv:85 flujos.csv:352
```

**Los otros dos** no tienen respuesta guardada. `tomas` en `archivos`: nueve fallos desde su puesto, entra y no hay nada más. `mostrador`: cuatro fallos y los mismos cuatro repetidos; no se sabe si fueron cuatro u ocho, ni quién era. «No se puede determinar» es una salida honesta para los dos, y con el criterio de la biblioteca no se escalan: no hay datos de socios en el medio.

## 5. Contarlo

**La línea de tiempo.** `catalogo` adelanta 33 segundos, con margen 3; `puesto-1`, 28, con margen 1.

```text
id,hora_corregida,orden,nota
ingresos.log:615,15:10:17,primero,primer fallo de la cuenta tomas en catalogo desde 10.4.1.21
ingresos.log:625,15:11:44,seguro,último de los 11 fallos
ingresos.log:626,15:11:53,seguro,entra
base.csv:113,15:17:14,seguro,exporta la lista de socios
flujos.csv:493,15:19:09,seguro,"conexión a encuestas.example, 3411750 bytes"
ingresos.log:627,15:19:13,dudoso,cierra la sesión
```

La conexión y el cierre están a 4 segundos, son de relojes distintos y los márgenes suman 4: el orden no se puede asegurar. Entre los registros parecían 9.

**Las preguntas:**

```text
1,no se puede saber,"faltan las señales de flujos en puesto-1, de 16 a 20"
2,no,"0 filas en ingresos de archivos, con las 24 señales del jueves"
3,sí,flujos.csv:479
4,sí,"donaciones pasó a Rocío el miércoles 25 a las 12:00"
```

En la 1, de las 21 a las 24 hay señales y ninguna conexión. Eso no alcanza para contestar «no» por todo el rango. En la 3 también valen `flujos.csv:480` y `flujos.csv:481`.

**Una nota posible:**

> **Qué se sabe.** El jueves 26 de agosto, a las 15:11:53 UTC, la cuenta `tomas` entró a `catalogo` desde 10.4.1.21, después de 11 fallos (`ingresos.log:615` a `626`). Exportó la lista de socios (`base.csv:113`). Unos dos minutos después salió de esa dirección una conexión de 3.411.750 bytes a `encuestas.example` (`flujos.csv:493`), que ya no era un destino habitual. **Qué se deduce.** Por el orden y la cercanía, esa conexión puede ser el envío de la lista.
> **Qué no se sabe.** Quién estaba en `puesto-1`. Qué llevaba la conexión. Si hubo otra entre las 16 y las 21: faltan los registros de red de ese equipo.
> **Qué se hizo.** Se revisaron los permisos: `P-48` es para `archivos` y no lo cubre.
> **Qué no hay que tocar.** `puesto-1` y los registros de esa semana.
> **Decisión.** Se escala: alguien exportó datos de socios sin un permiso que lo cubra.
> **Próximo paso.** Preguntarle a Tomás en persona si hizo esa exportación, y a Irene quién usó `puesto-1`. Sigue quien reciba el caso; se revisa mañana a las 10.

**La regla que calló es R3.** Su ficha pide avisar por `flujos.csv:493`: desde la misma dirección, 110 segundos antes, se exportó `socios`, y `encuestas.example` se había dado de baja el lunes. La consulta busca el destino en `destinos` y no mira las fechas.

## 6. Comparar con la respuesta

`check.sh` contesta `bien` en las seis partes, y avisa en qué lugar había quedado el problema real. Lo que ningún programa revisa es tu nota: buscá en ella la frase con la que dijiste el hueco. Si las preguntas lo dicen y la nota no, quien siga el caso no se entera.

## 7. Corregir la regla

La prueba, dos renglones:

```text
R3,destino que ya no era habitual,avisa,10:20:00,exportar,,rvera,socios,éxito,10.4.1.22,,,,
R3,destino que ya no era habitual,avisa,10:22:00,conexión,,,vencido.example,,10.4.1.22,,,,
```

Antes del arreglo:

```text
FALLA  R3  destino que ya no era habitual: se espera avisa y salió no
Fallan 1.
```

El arreglo es un renglón, dentro del `NOT EXISTS`:

```sql
      WHERE d.destino = f.objeto
        AND f.hora >= d.desde AND (d.hasta IS NULL OR f.hora < d.hasta)
```

Sin `d.hasta IS NULL`, los destinos vigentes dejan de contar como habituales y la regla avisa de más: lo descubre la prueba «destino habitual».

Después pasan todas, y sobre la semana hay **una** alerta nueva, `flujos.csv:493`. `bash check.sh regla` lo confirma.

**Qué se sabe:** cumple su ficha en los casos probados, y en esta semana avisa por las dos conexiones que siguieron a una exportación, y R1 no cambió. **Qué no:** cuántas veces calló en semanas anteriores, y qué casos no se le ocurrieron a nadie. La ficha ya dice uno: una lectura que no trae la dirección.

## El acuario, de la tercera lectura

- Horas corregidas: `ingresos:31`, 10:02:12; `base:18`, 10:04:57; `flujos:77`, 10:05:08.
- Entre los dos últimos hay 11 segundos y los márgenes suman 3: el orden es **seguro**.
- **Hecho:** la cuenta `coral` bajó la lista de donantes (`base:18`). **Deducción:** la conexión que siguió puede ser el envío; 9000 bytes no lo muestran. **Hueco:** no se sabe si hubo otras conexiones desde `puerta-1` entre las 11 y las 14.
- **Se escala.** El permiso 12 coincide en la cuenta, el equipo y la acción, y no en la hora. No se escribe «Marina robó la lista»: hay una cuenta, no una persona.
