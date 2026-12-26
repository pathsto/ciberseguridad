# Desafío 2 · Reparar una regla que parece buena y mostrar qué sigue sin ver

Cubre las clases 5 a 8 y se resuelve con lo visto hasta la 8.

**Alcanza con las clases esenciales.** La 5 ayuda, pero es para profundizar: no hace falta.

Una regla pasó sus tres pruebas y un informe dice que acierta el 91 %. Escribís los casos que faltaban, la reparás, calculás qué esperar de ella en un mes común y mostrás por dónde se le escapa el problema igual. Validás tu trabajo con un agente o con la solución para comparar. No hace falta esperar a nadie.

- **Ayuda permitida: documentación.** Valen las lecturas de las clases y la documentación de [SQLite](https://www.sqlite.org/lang_datefunc.html), en inglés. El asistente entra recién para validar.
- **Dónde se hace.** En tu computadora, con Python 3.9 o posterior, que ya trae SQLite. No se instala nada. Si no podés correrlo, seguí la regla en papel, caso por caso, y anotá «leído» en lugar de «ejecutado».
- **Cuánto lleva.** Alrededor de tres horas. Es una estimación: todavía no la medimos. Podés cortar al terminar cualquier parte y no hay límite de intentos.
- **No bloquea nada.** Podés seguir con la clase 9 aunque no lo hayas terminado.

## El caso

Caso ficticio. Una fábrica de hamacas les compra a varios proveedores: lonas, sogas, madera. Alguien teme esto: **que cambien la cuenta bancaria de un proveedor para quedarse con el próximo pago.** La hipótesis quedó escrita así:

> Se vería un cambio en la cuenta bancaria de un proveedor y, hasta 48 horas después, un pago enviado a ese proveedor.

Hay dos tablas, con las horas en UTC:

- **`cambios`**: `hora`, `proveedor`, `campo`, `actor`, `verificado`. En `campo` va qué se cambió: `cuenta`, `teléfono` o `alta`, si es un proveedor nuevo. En `verificado` va `sí` si llamaron al proveedor para confirmarlo, `no` si no llamaron y vacío (`NULL`) si nadie lo anotó.
- **`pagos`**: `id`, `hora`, `proveedor`, `actor`, `estado`. En `estado` va `enviado` o `rechazado`. La tabla no guarda a qué cuenta bancaria fue la plata.

`actor` es la cuenta de usuario que hizo cada cosa. Los pagos los puede hacer una persona o `pagador`, un servicio que paga solo. `verificado` es el único dato que puede venir vacío.

**Lo que la regla tiene que cumplir:**

1. Mira los pagos enviados. Uno rechazado no avisa.
2. Avisa si hubo un cambio en la **cuenta** de **ese mismo proveedor**. Los otros cambios no cuentan.
3. Entre el cambio y el pago pasan **de 0 a 172.800 segundos**, que son 48 horas, con los dos bordes adentro. Un pago anterior al cambio no avisa.
4. No importa quién hizo el cambio ni quién hizo el pago. Pueden ser distintos.
5. Un cambio con `verificado` en `sí` no cuenta. Con `no`, cuenta. Vacío, también: no consta que alguien haya llamado.
6. Cada cambio se mira solo. Si hay uno verificado y otro sin verificar, el segundo alcanza para avisar.
7. Cada pago sale **una sola vez**, aunque haya varios cambios.

## La regla que recibís

Es la versión 3 y está en [`regla.sql`](regla.sql). No cumple: tiene más de una falla.

```sql
SELECT p.id
FROM pagos AS p
JOIN cambios AS c ON c.proveedor = p.proveedor
WHERE p.estado = 'enviado'
  AND c.campo = 'cuenta'
  AND c.actor = p.actor
  AND date(c.hora) = date(p.hora)
  AND c.verificado <> 'sí'
ORDER BY p.id;
```

[`pruebas.py`](pruebas.py) prueba una regla con casos inventados. Trae los tres con los que venía. Bajá los dos archivos a una misma carpeta, abrí ahí la terminal y corré `python3 pruebas.py regla.sql`. En Windows, `py pruebas.py regla.sql`. Tiene que decir `3 de 3`.

## Qué hay que hacer

**1. Los casos que faltan.** En `pruebas.py`, debajo de los tres que vienen, sumá los que hagan falta. Lo que tiene que avisar sale de los siete requisitos, no de lo que hace la regla. Este es uno de los que vienen:

```python
caso("otro proveedor",
     [("2027-08-10T14:00:00Z", "lonas", "cuenta", "mirta", "no")],
     [("p1", "2027-08-10T15:30:00Z", "sogas", "mirta", "enviado")],
     [])
```

La primera lista son los cambios; la segunda, los pagos; la última, los `id` que tienen que avisar. Un `verificado` vacío se escribe `None`, sin comillas.

Tus casos, junto con los tres que vienen, tienen que descubrir **cualquier regla que rompa uno solo de los siete requisitos**. Anotá cuáles fallan con la regla recibida.

**2. La regla reparada.** Es la versión 4. Guardala en `mi-regla.sql` y corré `python3 pruebas.py mi-regla.sql`. Entregá:

- la regla completa. Tiene que devolver una columna, el `id` del pago;
- cada falla de la versión 3 y qué hacía: callar cuando tenía que avisar, avisar cuando no, o avisar dos veces;
- la explicación habitual de un aviso, sin nada malo de por medio, y el **primer paso** de quien lo recibe. Pensá qué dato de la ficha del proveedor no conviene usar para confirmar.

**3. Qué esperar de ella.** Probaron la versión 4 con pagos de ensayo:

| | Con aviso | Sin aviso |
| --- | --- | --- |
| 100 pagos con el problema, puestos a propósito | 100 | 0 |
| 500 pagos normales | 10 | 490 |

Los 100 se armaron igual: en el equipo `oficina`, cambiando la cuenta desde el panel, y con el pago dentro del plazo. En un mes común la fábrica envía 1.600 pagos y se supone que 2 tienen el problema.

El informe dice: «La regla acierta el 91 %. No se le escapa nada: vio 100 de 100». Entregá, con las cuentas:

- de dónde sale ese 91 % y qué mide;
- cuántos avisos se esperan en un mes común y qué parte serían ciertos, si se comporta igual que en el ensayo;
- hasta qué porcentaje de casos así podría escaparse, con lo que mostró el ensayo;
- por qué los avisos del mes, solos, no alcanzan para saber cuántos problemas se escaparon;
- la frase del informe, reescrita para que se sostenga.

**4. Qué sigue sin ver.** El cambio de cuenta se puede hacer desde cuatro equipos. Esto es lo que se sabe de ayer, 11 de agosto de 2027:

| Equipo | Señales de `cambios` que llegaron ayer | Pruebas de la regla |
| --- | --- | --- |
| `oficina` | 24, una por hora | Versión 4: tenía que avisar y avisó |
| `taller` | 24, una por hora | Versión 3: tenía que avisar y avisó. Versión 4: no tenía que avisar y no avisó |
| `sucursal` | 24: la de las 09 está dos veces y falta la de las 17 | Versión 4: tenía que avisar y avisó |
| `portatil` | Ninguna | Versión 4: tenía que avisar y avisó |

Los pagos salen de un solo lugar, `banco`, que ayer mandó sus 24 señales.

- **Los estados.** Para cada equipo, el primero que corresponda: `sin dato`, si no llegó el registro o le falta alguna hora; `con dato y sin regla`; `con regla sin probar`, si no hay una prueba donde la versión de hoy tenía que avisar y avisó; `probada`. Con el motivo, y en cuántos de los cuatro equipos te enterarías.
- **Las formas.** Para cada una de estas cinco, decí si la versión 4 la ve, qué requisito o qué dato que falta lo decide y, en las que no ve, qué ayudaría: cambiar esta regla, escribir otra o sumar un registro.
  - **a.** Cambiar la cuenta desde el panel y pagar tres horas después.
  - **b.** Cambiar la cuenta y esperar al pago del mes, doce días después.
  - **c.** Dar de alta un proveedor nuevo, `lonas-sur`, con una cuenta propia, y pagarle.
  - **d.** Cambiar la cuenta, marcarla como verificada sin haber llamado, y pagar.
  - **e.** No tocar la ficha del proveedor: escribir otra cuenta de destino en la página del banco, al cargar el pago.
- **La decisión.** Hay tiempo para trabajar en un solo hueco, de equipo o de forma. Elegí cuál y por qué. De los que quedan, elegí uno y escribí qué no se va a ver, por qué se acepta y qué día se revisa.

## Qué tenés que lograr

1. **Tus casos descubren** cualquier regla que rompa uno de los siete requisitos (parte 1).
2. **Tu regla los cumple todos,** con cualquier dato, y quien recibe el aviso sabe qué hacer (parte 2).
3. **Decís qué se midió y qué no,** sin prometer de más (parte 3).
4. **Mostrás qué sigue sin verse,** por equipo y por forma, y qué se hace con eso (parte 4).

## Qué entregás

Un solo texto con las cuatro partes. En la 1, tus casos tal como están en `pruebas.py`. En la 2, la regla.

## Validá tu trabajo

### Con un agente

1. Abrí [`validador.md`](validador.md) y copiá el texto entero. En GitHub, usá el botón *Copy raw file*. **Hacelo cuando tengas tu trabajo terminado:** adentro están los resultados.
2. Pegalo en el asistente que uses. Sirve uno gratuito. Cuando te pida el trabajo, pegá tus cuatro partes, sin datos personales.
3. Por cada objetivo contesta **«logrado»** o **«todavía no»**, con un caso concreto. Si falta algo, te da una pista y no la solución. Corregí y volvé a pegar tu trabajo entero.

**El agente puede equivocarse**, también cuando suena seguro: puede decir que corrió una regla que no corrió, leer mal un `NULL` o aprobar de más. No le creas sin mirar:

- **Si dice que tu regla falla,** pedile el caso y escribilo en `pruebas.py`. Correlo.
- **Si dice que se te escapa una regla rota,** pedile qué requisito rompe. Hacé ese cambio en una copia de tu regla y corré tus casos.
- **Si discute una cuenta,** hacela vos con los números de la tabla.
- **Si discute un estado o una forma,** pedile qué fila o qué requisito lo decide.
- Si no coincide con lo que dijo, vale lo que comprobaste. Mostráselo y pedile que revise.
- Si inventa requisitos, te da la solución o sigue confundido, empezá un chat nuevo o validate sin agente.

### Sin un agente

Usá [`comparar.md`](comparar.md). Trae los casos, una regla que cumple, catorce versiones rotas, las cuentas y las formas. Alcanza para cerrar el desafío. Abrilo cuando tengas tu trabajo terminado.

## Cuándo está cumplido

Lo decidís vos. Está cumplido cuando **los cuatro objetivos quedan en «logrado»** y comprobaste un caso concreto de cada uno. No se promedia: si uno queda en «todavía no», corregí y volvé a validar.

## Si te trabás

- **Todos tus casos pasan con la regla recibida.** Tomá los requisitos de a uno y preguntate: si la regla rompiera este, ¿con qué datos se notaría? Volvé a la [lectura 1 de la clase 6](../../clases/06-probar-una-regla/lectura-1.md).
- **Un caso falla y no sabés por qué.** Si cambia más de una cosa respecto de uno que anda, partilo en dos.
- **El cambio con `verificado` vacío no avisa.** Volvé a la [lectura 3 de la clase 6](../../clases/06-probar-una-regla/lectura-3.md).
- **No te sale el plazo.** `strftime('%s', hora)` da los segundos, y dos se pueden restar. Está en la [lectura 2 de la clase 6](../../clases/06-probar-una-regla/lectura-2.md).
- **Las cuentas del mes te dan raras.** Hacelas en dos partes: los que tienen el problema y los normales. Volvé a la [lectura 1 de la clase 7](../../clases/07-medir-una-deteccion/lectura-1.md).
- **Dudás entre dos estados.** Preguntalos en orden y quedate con el primero. Volvé a la [lectura 1 de la clase 8](../../clases/08-cobertura/lectura-1.md).
- **Pasaron veinte minutos y no avanzás.** Dejalo y volvé otro día, o abrí `comparar.md` y leé solo la primera parte.

> **Fuente:** el caso, la regla y los números son propios. Que un modelo puede presentar con seguridad algo falso está en [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), sección 2.2, en inglés.
