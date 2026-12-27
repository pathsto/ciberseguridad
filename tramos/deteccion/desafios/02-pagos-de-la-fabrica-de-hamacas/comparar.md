Va en el mismo orden que la consigna: podés leer una parte y corregir antes de pasar a la siguiente. Si usás un asistente, también sirve para revisar lo que te conteste.

## 1. Los casos

Con los diez primeros, más los tres que venían, alcanza para la parte 1. El último es para probar tu regla en la parte 2. Los tuyos pueden ser otros:

```python
C = "2027-08-10T14:00:00Z"
caso("paga otra cuenta", [(C, "lonas", "cuenta", "mirta", "no")], [("p1", "2027-08-10T15:30:00Z", "lonas", "pagador", "enviado")], ["p1"])
caso("verificado vacío", [(C, "lonas", "cuenta", "mirta", None)], [("p1", "2027-08-10T15:30:00Z", "lonas", "mirta", "enviado")], ["p1"])
caso("48 horas justas", [(C, "lonas", "cuenta", "mirta", "no")], [("p1", "2027-08-12T14:00:00Z", "lonas", "mirta", "enviado")], ["p1"])
caso("un segundo tarde", [(C, "lonas", "cuenta", "mirta", "no")], [("p1", "2027-08-12T14:00:01Z", "lonas", "mirta", "enviado")], [])
caso("pagó antes del cambio", [(C, "lonas", "cuenta", "mirta", "no")], [("p1", "2027-08-10T13:00:00Z", "lonas", "mirta", "enviado")], [])
caso("el mismo segundo", [(C, "lonas", "cuenta", "mirta", "no")], [("p1", C, "lonas", "mirta", "enviado")], ["p1"])
caso("dos cambios, un aviso", [(C, "lonas", "cuenta", "mirta", "no"), ("2027-08-10T14:20:00Z", "lonas", "cuenta", "mirta", "no")], [("p1", "2027-08-10T15:30:00Z", "lonas", "mirta", "enviado")], ["p1"])
caso("pago rechazado", [(C, "lonas", "cuenta", "mirta", "no")], [("p1", "2027-08-10T15:30:00Z", "lonas", "mirta", "rechazado")], [])
caso("cambió el teléfono", [(C, "lonas", "teléfono", "mirta", "no")], [("p1", "2027-08-10T15:30:00Z", "lonas", "mirta", "enviado")], [])
caso("uno verificado y otro no", [(C, "lonas", "cuenta", "mirta", "no"), ("2027-08-10T14:20:00Z", "lonas", "cuenta", "mirta", "sí")], [("p1", "2027-08-10T15:30:00Z", "lonas", "mirta", "enviado")], ["p1"])
caso("dos pagos, dos avisos", [(C, "lonas", "cuenta", "mirta", "no")], [("p1", "2027-08-10T15:30:00Z", "lonas", "mirta", "enviado"), ("p2", "2027-08-10T16:00:00Z", "lonas", "mirta", "enviado")], ["p1", "p2"])
```

La regla recibida falla en cinco: «paga otra cuenta», «verificado vacío», «48 horas justas», «pagó antes del cambio» y «dos cambios, un aviso».

**Para saber si los tuyos alcanzan,** tomá la regla de la parte 2 y hacele estos cambios, de a uno. Corré tus casos y volvé a la regla buena antes del siguiente. Con cada cambio tiene que fallar por lo menos uno.

`PLAZO` es el renglón `AND strftime('%s', p.hora) - strftime('%s', c.hora) BETWEEN 0 AND 172800`. `VERIFICADO` es el renglón `AND (c.verificado IS NULL OR c.verificado <> 'sí')`.

| Versión | Cambio | Requisito que rompe | Un caso que la descubre |
| --- | --- | --- | --- |
| A | sumar `AND c.actor = p.actor` | 4 | paga otra cuenta |
| B | `PLAZO`: `AND date(c.hora) = date(p.hora)` | 3 | 48 horas justas |
| C | `VERIFICADO`: `AND c.verificado <> 'sí'` | 5 | verificado vacío |
| D | `JOIN cambios` en lugar de `EXISTS` | 7 | dos cambios, un aviso |
| E | `PLAZO`: hasta `172799` | 3 | 48 horas justas |
| F | `PLAZO`: hasta `172801` | 3 | un segundo tarde |
| G | `PLAZO`: la resta adentro de `abs( )` | 3 | pagó antes del cambio |
| H | `PLAZO`: desde `1` | 3 | el mismo segundo |
| I | sacar `p.estado = 'enviado'` y el `AND` que le sigue | 1 | pago rechazado |
| J | sacar `AND c.campo = 'cuenta'` | 2 | cambió el teléfono |
| K | sacar `c.proveedor = p.proveedor` y el `AND` que le sigue | 2 | otro proveedor |
| L | `VERIFICADO`: `AND c.verificado IS NULL` | 5 | lo que se busca |
| M | sacar `VERIFICADO` | 5 | cambio verificado |
| N | sumar al final, antes de `ORDER BY`, `AND NOT EXISTS (SELECT 1 FROM cambios AS v WHERE v.proveedor = p.proveedor AND v.verificado = 'sí')` | 6 | uno verificado y otro no |

La versión D queda así:

```sql
SELECT p.id
FROM pagos AS p
JOIN cambios AS c ON c.proveedor = p.proveedor
WHERE p.estado = 'enviado'
  AND c.campo = 'cuenta'
  AND (c.verificado IS NULL OR c.verificado <> 'sí')
  AND strftime('%s', p.hora) - strftime('%s', c.hora) BETWEEN 0 AND 172800
ORDER BY p.id;
```

**El objetivo 1 queda en «logrado»** si todos tus casos pasan con la regla de la parte 2 y si descubren las catorce versiones, y si anotaste cuáles fallan con la regla recibida: corré `pruebas.py` con `regla.sql` y compará. Si un caso no pasa con la regla de la parte 2, lo esperado está mal: volvé a los requisitos.

## 2. La regla

```sql
SELECT p.id
FROM pagos AS p
WHERE p.estado = 'enviado'
  AND EXISTS (
      SELECT 1 FROM cambios AS c
      WHERE c.proveedor = p.proveedor
        AND c.campo = 'cuenta'
        AND (c.verificado IS NULL OR c.verificado <> 'sí')
        AND strftime('%s', p.hora) - strftime('%s', c.hora) BETWEEN 0 AND 172800
  )
ORDER BY p.id;
```

`c.verificado IS NOT 'sí'` hace lo mismo que el paréntesis, en SQLite. También vale unir las tablas y usar `SELECT DISTINCT p.id`.

**Las cuatro fallas de la versión 3:**

| Falla | Qué hacía |
| --- | --- |
| `c.actor = p.actor` | Callaba si pagaba otra persona o el servicio `pagador` |
| `date(c.hora) = date(p.hora)` | Callaba si el pago caía en otro día, aunque hubieran pasado diez minutos. Y avisaba de pagos **anteriores** al cambio, si eran del mismo día |
| `c.verificado <> 'sí'` | Callaba con el dato vacío: comparar con `NULL` no da verdadero |
| `JOIN` | Avisaba dos veces si había dos cambios |

Podés haberlas contado de otra forma, si está todo lo que hacían. Las tres pruebas no lo mostraban: el mismo actor, el mismo día, `verificado` completo y un solo cambio.

**La explicación habitual:** el proveedor cambió de banco, avisó, y nadie anotó si lo llamaron para confirmarlo.

**El primer paso:** llamar al proveedor a un número que ya se tenía de antes, por ejemplo el de una factura vieja, y preguntarle si cambió la cuenta. No sirven ni el teléfono de la ficha ni el del mensaje que pidió el cambio: quien cambió la cuenta pudo cambiar también el teléfono. Pedirle al banco que frene el pago, si todavía se puede, también es un buen primer paso.

**Una trampa si usaste `datetime()`.** `datetime(c.hora, '+48 hours')` devuelve `2027-08-12 14:00:00`, con un espacio en lugar de la `T` y sin la `Z`. Si la comparás con `p.hora` tal como está, compara textos con formas distintas y se equivoca en el último día del plazo. Hay que pasar las dos por `datetime()`.

**El objetivo 2 queda en «logrado»** si tu regla devuelve solo el `id` y pasa los catorce casos, si nombraste las cuatro fallas y qué hacían, si la explicación habitual no tiene nada malo de por medio y si el primer paso no confirma con un dato que se pudo cambiar en la misma ficha.

## 3. Qué esperar

- **El 91 %** es 100 de 110: de los avisos del ensayo, cuántos eran ciertos. Es la precisión **del ensayo**, donde uno de cada seis pagos tenía el problema porque alguien lo decidió así.
- **En un mes común** hay 2 pagos con el problema y 1.598 normales. Si avisa en los 2 y en 10 de cada 500 normales, que es el 2 %, son 2 + 32 = **unos 34 avisos**. Los ciertos son 2 de 34: **cerca del 6 %**.
- **Lo que podría escaparse.** Con 0 perdidos en 100 casos, el tope es cerca de 3 ÷ 100: **hasta el 3 %**, y solo de casos como esos: desde `oficina`, por el panel y con el pago dentro del plazo.
- **Los avisos del mes no alcanzan** para saber cuántos se escaparon, porque lo que se escapó no dejó aviso. Falta saber cuántos problemas hubo.

**La frase,** por ejemplo:

> En un ensayo con 100 pagos con el problema y 500 normales, la versión 4 avisó en los 100 y en 10 normales. En un mes común esperamos unos 34 avisos, y que sirvan cerca de 2. De casos como los del ensayo podría escaparse hasta cerca del 3 %. No probamos otros equipos ni otras formas de desviar un pago.

**El objetivo 3 queda en «logrado»** si las tres cuentas coinciden, con el redondeo que hayas usado, si dijiste que los avisos no muestran lo que se escapó y si tu frase dice sobre cuántos casos se midió y no promete nada sobre lo que no se probó.

## 4. Qué sigue sin ver

**Los estados:**

| Equipo | Estado | Motivo |
| --- | --- | --- |
| `oficina` | probada | Llegaron las 24 horas y la versión 4 avisó |
| `taller` | con regla sin probar | La prueba con aviso es de la versión 3. La de la 4 muestra que se calla, y eso también lo hace una regla rota |
| `sucursal` | sin dato | Son 24 líneas y 23 horas: falta la de las 17 |
| `portatil` | sin dato | No llegó nada ayer, aunque la prueba haya salido bien |

Te enterarías en **uno de cuatro equipos**.

**Las formas:**

| Forma | ¿La ve? | Qué lo decide | Qué ayudaría |
| --- | --- | --- | --- |
| a | Sí | Está dentro del plazo | |
| b | No | El plazo: doce días son más de 48 horas | Alargar el plazo de esta regla, que va a dar más avisos, u otra regla: el primer pago después de un cambio sin verificar, sin importar cuándo |
| c | No | No cambió una cuenta: es un `alta` | Otra regla, sobre las altas. El dato está en `cambios` |
| d | No | La excepción del requisito 5 | Un registro: quién llamó, cuándo y a qué número. Otra regla sobre los cambios verificados por la misma persona que los hizo ayuda si se anota quién verificó |
| e | No | Ninguna de las dos tablas guarda a qué cuenta fue la plata | Un registro: la cuenta de destino de cada pago. Una regla mejor sobre los mismos datos no alcanza |

**También ayudan:** en la b, que una persona revise el pago del mes contra otro papel; en la c, ampliar esta regla para que mire las altas; en la d, sacar la excepción, si decís que va a avisar de más.

La regla ve **una de cinco formas**, y eso donde llegan los datos.

**La decisión,** por ejemplo: «Trabajamos en que llegue el registro de `portatil`. Es el equipo del que no sabemos nada, y el arreglo sirve para cualquier regla. Aceptamos no ver la forma b: el pago del mes lo revisa una persona contra la factura. Se revisa el 11 de noviembre de 2027». Elegir otro hueco también vale, si el motivo habla del daño, de si te enterarías por otro lado o de lo que cuesta.

**El objetivo 4 queda en «logrado»** si coinciden los cuatro estados, con su motivo, la cuenta de uno de cuatro y las cinco formas con lo que las decide, si lo que proponés podría ver de verdad esa forma, si la decisión tiene un motivo y si lo que aceptás dice qué no se va a ver, por qué y qué día se revisa.

## 5. Cómo seguir

- **Los cuatro objetivos en «logrado»:** el desafío está cumplido. Guardá tu regla y tus casos.
- **Alguno en «todavía no»:** corregí y repetí la parte que corresponde. Si necesitaste copiar la solución, cerrala y escribila de nuevo otro día, sin mirar.
- **Si un asistente te dijo otra cosa,** escribí su caso en `pruebas.py` y corré las dos reglas. Vale lo que sale, comparado con los requisitos.

**Lo que esto no demuestra:** la regla, los casos y las catorce versiones se corrieron con Python y SQLite. Los números del ensayo son inventados: sirven para hacer la cuenta, no dicen cómo anda una regla así en una empresa de verdad.

> **Fuente:** el caso, la regla y los números son propios. El tope de 3 ÷ *n*, de [Rule of three (statistics)](https://en.wikipedia.org/w/index.php?title=Rule_of_three_(statistics)&oldid=1322415534), de colaboradores de Wikipedia, en inglés, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: aplicación al caso.
