# Una resolución de referencia

Las salidas son del laboratorio, con Python 3.14.3 y SQLite 3.53.4 en macOS. Tus casos pueden ser otros. Si una salida tuya es distinta, anotala y buscá la causa.

## 1. Leer Sigma

- **`definition`** describe el registro: qué nivel de detalle hace falta o qué hay que configurar para que exista. El conversor no la usa: «It is not automatically evaluated by the converters». Es para quien lee.
- **En un mapa, «y»; en una lista, «o».** «All elements of a map are joined with a logical 'AND'». En la lista de `EventID` del ejemplo, alcanza con uno de los dos números.
- **`null`** pide cuidado especial y no puede estar en una lista de valores. Para decir «no es `null`» hace falta un grupo propio, que se niega en la condición. El efecto depende del sistema donde corre la regla: «The application of these values depends on the target SIEM system». Un SIEM es el sistema que junta los registros y corre las reglas.

**Las cinco partes:** se busca una exportación de `socios` con éxito; cerca tuvo que haber un `sudo` con éxito; los une el equipo; el plazo es de 0 a 600 segundos, con los bordes adentro; se exceptúa lo que se sabe que hizo `copias`.

## 2. Ocho eventos

Un juego que alcanza:

```text
nombre,hora,equipo,actor,accion,objeto,resultado,avisa
a los cinco minutos,14:05:00,servidor,tomas,exportar,socios,éxito,sí
justo en el borde,14:10:00,servidor,tomas,exportar,socios,éxito,sí
un segundo tarde,14:10:01,servidor,tomas,exportar,socios,éxito,no
actor vacío,14:05:00,servidor,,exportar,socios,éxito,sí
servicio de copias,14:05:00,servidor,copias,exportar,socios,éxito,no
otro equipo,14:05:00,pc-camion,tomas,exportar,socios,éxito,no
antes del sudo,13:58:00,servidor,tomas,exportar,socios,éxito,no
otra lista,14:05:00,servidor,tomas,exportar,libros,éxito,no
```

| Caso | Qué error descubre |
| --- | --- |
| Justo en el borde | El plazo termina un segundo antes |
| Un segundo tarde | El plazo es más largo |
| Actor vacío | La excepción descarta lo que no se sabe |
| Servicio de copias | Falta la excepción |
| Otro equipo | Falta unir por equipo |
| Antes del sudo | No se mira el orden |
| Otra lista | Falta la condición del objeto |

`bash check.sh casos` contesta `Los 8 casos coinciden con la hipótesis.` Los tuyos pueden ser otros. Una exportación con `fallo` también sirve.

La prueba de la línea repetida:

```python
    def test_repetida(self):
        agregar(self.con, id="E1", fuente="base", hora="14:05:00", equipo="servidor",
                actor="tomas", accion="exportar", objeto="socios", resultado="éxito")
        agregar(self.con, id="E2", fuente="base", hora="14:05:00", equipo="servidor",
                actor="tomas", accion="exportar", objeto="socios", resultado="éxito",
                hora_llegada="14:40:00", repite="E1")
        self.assertEqual(avisos(self.con), ["E1"])
```

## 3. La regla y la excepción

Con `NOT e.actor = 'copias'` falla un caso, el del actor vacío:

```text
FAIL: test_casos (test_regla.PruebasDeLaRegla.test_casos) [actor vacío]
AssertionError: Lists differ: [] != ['E1']
FAILED (failures=1)
```

La tabla de los tres actores:

```text
copias (0, 0)
tomas (1, 1)
None (None, 1)
```

**Por qué callaba.** Con el actor vacío, `actor = 'copias'` da desconocido, y `NOT` de algo desconocido sigue siendo desconocido. `WHERE` solo deja pasar lo verdadero, así que descarta la fila. La hipótesis exceptúa las exportaciones que **se sabe** que hizo `copias`, y de esta no se sabe: tenía que avisar.

La regla corregida:

```sql
SELECT e.id, e.hora, e.equipo, e.actor
FROM eventos AS e
WHERE e.fuente = 'base'
  AND e.accion = 'exportar'
  AND e.objeto = 'socios'
  AND e.resultado = 'éxito'
  AND e.repite IS NULL
  AND e.actor IS NOT 'copias'
  AND EXISTS (
      SELECT 1
      FROM eventos AS s
      WHERE s.fuente = 'ingresos'
        AND s.accion = 'sudo'
        AND s.resultado = 'éxito'
        AND s.equipo = e.equipo
        AND strftime('%s', e.hora) - strftime('%s', s.hora) BETWEEN 0 AND 600
  )
ORDER BY e.hora;
```

También vale `(e.actor <> 'copias' OR e.actor IS NULL)`, que funciona igual en otras bases. `NOT IN ('copias')` y `<> 'copias'` solos tienen la misma falla que `NOT`.

Si restaste con `julianday(...) * 86400`, el borde puede fallar: entre las 14:00:00 y las 14:10:00 da 600,0000044 y no 600. Es un número con decimales, y no siempre cae justo. `strftime('%s', ...)` da segundos enteros.

**Lo que esto no demuestra:** que la regla sirva. Muestra que cumple la hipótesis. Si la hipótesis es mala, la regla también.

## 4. Al revés

Sin la condición de `repite`, falla `test_repetida` con `['E1', 'E2'] != ['E1']`. Con los ocho casos de arriba:

```text
== rotas
bien   una regla que cumple la hipótesis pasa tus pruebas (métodos test_: 2)
bien   version-1 falla en: caso «antes del sudo»
bien   version-2 falla en: caso «actor vacío»
bien   version-3 falla en: caso «otro equipo»
bien   version-4 falla en: caso «justo en el borde»
bien   una regla que cuenta las líneas repetidas falla en tu prueba
Tus pruebas descubren las cuatro versiones rotas y la de la línea repetida.
```

| Versión | Qué cambió | En la biblioteca |
| --- | --- | --- |
| 1 | `<= 600` en lugar de `BETWEEN 0 AND 600` | Avisa de más: un `sudo` de la tarde «explica» exportaciones de la mañana |
| 2 | `NOT e.actor = 'copias'` | Calla de más: pierde lo que no tiene actor |
| 3 | No une por equipo | Avisa de más: junta un `sudo` del ómnibus con una exportación de la sede |
| 4 | `BETWEEN 0 AND 599` | Calla de más: pierde el borde |

Las que callan de más son las que nadie va a reclamar.

## 5. Un día de registros

```text
id           hora                  equipo    actor
base.log:4   2026-11-12T13:44:02Z  servidor  tomas
base.log:9   2026-11-12T14:40:00Z  servidor  -
base.log:15  2026-11-12T15:26:08Z  servidor  asistente-catalogo
3 avisos
```

- **Las que no avisan:** `base.log:3` es de `copias`. `base.log:5` es 721 segundos después del `sudo`. En `base.log:8`, el `sudo` fue en `pc-camion`. `base.log:13` es la línea repetida de `base.log:9`. En `base.log:12` fallaron los dos. `base.log:14` exporta otra lista.
- **Con `NOT`** salen dos: se pierde `base.log:9`, a 600 segundos justos de un `sudo` de `mostrador` y sin actor. Es el que más preguntas deja.
- **Las 15:26.** Cumple la hipótesis, que no pide que sea la misma cuenta. No muestra que el agente haya usado `sudo`: lo usó `copias`, para arrancar su copia. Puede ser un falso positivo. Primero miraría si `tomas` pidió esa lista y si el agente tenía permiso para sacarla.
- **Las 16:15.** No se puede escribir. La señal de `base` en `servidor` no llegó a las 16:00, así que de esa hora no hay datos: pudo haber una exportación y no la veríamos. Lo que se puede escribir: «desde las 16:00 no hay registros de la base de `servidor`; no se sabe si alguien exportó».

## 6. Sigma y la ficha

```yaml
title: Exportación de la lista de socios poco después de usar sudo
status: experimental
description: Alguien exporta la lista de socios hasta diez minutos después de un sudo en el mismo equipo
correlation:
    type: temporal_ordered
    rules:
        - sudo_con_exito
        - exporta_socios
    group-by:
        - equipo
    timespan: 10m
falsepositives:
    - Una exportación pedida para un envío a los socios, cerca de una tarea de mantenimiento
level: medium
---
title: Uso de sudo con éxito
name: sudo_con_exito
logsource:
    product: amancay
    service: ingresos
detection:
    seleccion:
        accion: sudo
        resultado: éxito
    condition: seleccion
---
title: Exportación de la lista de socios
name: exporta_socios
logsource:
    product: amancay
    service: base
detection:
    seleccion:
        accion: exportar
        objeto: socios
        resultado: éxito
        repite: null
    excepcion_copias:
        actor: copias
    sin_actor:
        actor: null
    condition: seleccion and (sin_actor or not excepcion_copias)
```

`seleccion and not excepcion_copias` se lee bien, pero deja que cada sistema decida qué pasa sin actor. Con `sin_actor` queda escrito. `timespan: 600s` también vale.

**La ficha:**

- **Qué busca.** Que alguien use permisos de administración para llevarse la lista de socios.
- **Qué registros necesita.** `ingresos` y `base` del mismo equipo. Están llegando si está la señal de cada hora.
- **Falsos positivos conocidos.** Una exportación pedida para un envío, cerca de una tarea de mantenimiento. Un `sudo` de `copias` seguido de otra cuenta que exporta, como el de las 15:26.
- **Qué no ve.** Quien espera más de diez minutos; quien usa `sudo` en un equipo y exporta en otro; quien usa la cuenta `copias`; quien copia el archivo de la base sin exportar, porque no deja ese evento; una exportación con resultado `desconocido`; y todo lo que pase en horas sin señal.
- **Primer paso.** Mirar qué `sudo` hubo en los diez minutos anteriores, de qué cuenta y con qué comando, y buscar si alguien pidió esa lista. Un pedido anterior a la exportación, con la misma lista, la explica. Con `mostrador` no se sabe qué persona fue: es una cuenta compartida.
- **Cómo se probó.** Ocho casos y una prueba de línea repetida, que descubren cinco versiones rotas, y cuatro horas del 12 de noviembre, con datos inventados. No se midió cuántos avisos da en una semana.

Con el aviso de las 14:40, el primer paso lleva a `mostrador`, que a las 14:30 abrió una sesión de administración con `sudo -i`. No dice quién: lo siguiente es ver qué ingresos hubo a esa hora.

## 7. El taller de barriletes

| Borrado | La regla | La hipótesis | Por qué |
| --- | --- | --- | --- |
| B1 | Avisa | Avisa | `ana` ingresó 240 segundos antes |
| B2 | **Calla** | **Avisa** | No dice quién borró, y hubo un ingreso a las 10:00:00 |
| B3 | Calla | Calla | Es de `limpieza` |
| B4 | Avisa | Avisa | Son 600 segundos justos |
| B5 | Calla | Calla | El ingreso de `beto` falló |

**La condición.** No es la excepción: `(b.actor <> 'limpieza' OR b.actor IS NULL)` trata bien el dato vacío. Es la unión, `i.actor = b.actor`. Con el actor vacío da desconocido para todos los ingresos, y `EXISTS` no encuentra ninguno. El mismo dato que falta puede hacer callar a la regla en más de un lugar.

**El arreglo:** `AND (i.actor = b.actor OR b.actor IS NULL)`. Cambiar `=` por `IS` no alcanza: solo encontraría ingresos que tampoco dicen quién fue.

**Los dos casos.** Que falle antes y pase ahora: un borrado sin actor, a los cinco minutos de un ingreso de `ana`; avisa. Que vigile el arreglo: un borrado de `carla` a los dos minutos del ingreso de `ana`, sin ingreso de `carla`; no avisa. Sin el segundo, alguien podría borrar toda la condición de la cuenta y las pruebas pasarían.

**Algo permitido que va a avisar:** quien ingresa y borra planos viejos porque es su tarea. También un borrado sin actor hecho por `limpieza`, si hubo un ingreso cerca: la regla no puede saberlo.

## La lectura para completar

A la consulta del club le falta la **excepción** de `carga-anual`. Va en la consulta de **adentro**, la del alta, porque lo que se exceptúa es quién hizo el alta: `AND a.actor IS NOT 'carga-anual'`. Afuera, `p.actor` diría quién abrió la puerta, que es otra pregunta. La pieza de Sigma de la lectura tiene además un hueco: no dice qué pasa con un alta sin actor.
