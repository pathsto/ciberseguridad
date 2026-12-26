# Solución de referencia

Tus frases pueden ser otras. Lo que tiene que coincidir son las filas, los números y qué dato decide cada caso. Las salidas son reales, de macOS con Python 3.14.3, el 23 de diciembre de 2026.

## 1. La lectura y los papeles

- **Por qué termina la vida útil:** se cumple un plazo fijado desde el comienzo, quien ataca cambia de método o quien defiende arregla el problema. Hay uno que no depende de ninguno de los dos: que cambie o cierre un servicio de otros que se estaba usando.
- **Qué se hace:** sacarlo de la detección, para tener menos falsos positivos.
- **De más a menos precisa:** el servidor propio de quien ataca, el servicio en la nube que reasigna direcciones y el sitio legítimo atacado, que sigue recibiendo visitas normales.
- **Por qué dice menos:** cada vez más equipos comparten una misma dirección al mismo tiempo, por la nube, los proxies, las VPN y la traducción de direcciones a gran escala (NAT).
- **La predicción:** cualquiera sirve si la razón es buena. Dan más de una fila posible los papeles que nombran dos veces lo mismo: `puesto-2` en el inventario, `tomas` en las cuentas y `203.0.113.99` en la lista.

## 2. Seis alertas a mano

| Alerta | Inventario | Cuentas | Cambios | Sospechosas | Qué lo decide |
| --- | --- | --- | --- | --- | --- |
| AL-01 | I4 | K5 | — | — | S1 nombra la dirección y venció el 1 de diciembre. La alerta es del 7 |
| AL-05 | I7 | — | — | S2 | No trae cuenta. S2 está vigente y es compartida |
| AL-06 | I5 | K2 | — | — | `puesto-2` y el rol de `tomas` cambian recién el 9 a las 15:00 |
| AL-07 | I1 | K1 | — | — | C2 es a esa hora y con esa cuenta, pero en `catalogo` |
| AL-09 | I6 | K3 | C3 | — | Las 15:00:00 justas ya son del período nuevo |
| AL-10 | — | — | — | S4 | `tablet-1` no está en el inventario. S3 venció en octubre; S4 vale |

La raya es «ninguna». Había más de una fila posible en AL-06 y AL-09, por el equipo y por la cuenta, y en AL-10, por la dirección.

La «ninguna» que más preocupa es la del inventario en AL-10: es un equipo del que no se sabe nada, conectado con una dirección señalada. También se puede defender la de los cambios en AL-07, porque deja un borrado sin explicación.

## 3. La consulta corregida

Los cuatro errores:

| Error | Qué hacía | ¿Cambiaba la cantidad de filas? |
| --- | --- | --- |
| `inventario` se unía sin fechas | AL-06 y AL-09 salían dos veces, con dos dueños | Sí, dos de más |
| `sospechosas` se unía sin fechas | AL-10 salía dos veces, y AL-01 figuraba señalada | Sí, una de más |
| `cambios` se unía sin el equipo | AL-07 tomaba el cambio de `catalogo` | No |
| `COALESCE(i.importancia, 'baja')` | AL-05 y AL-10 quedaban como poco importantes | No |

Había, entonces, **dos** que la cuenta no muestra. Se encuentran comparando con las filas hechas a mano, o leyendo cada unión y preguntando qué falta comparar.

Las tres uniones corregidas. La columna queda `COALESCE(i.importancia, 'sin dato')`:

```sql
LEFT JOIN inventario AS i
    ON i.equipo = a.equipo
    AND i.desde <= a.hora
    AND (i.hasta IS NULL OR a.hora < i.hasta)
LEFT JOIN cambios AS c
    ON c.equipo = a.equipo
    AND c.desde <= a.hora
    AND a.hora < c.hasta
LEFT JOIN sospechosas AS s
    ON s.direccion = a.direccion
    AND s.desde <= a.hora
    AND a.hora < s.vence
```

El resultado:

```text
$ python3 amancay.py ver
id     dueno       importancia  cuenta                             cambio                                      direccion
AL-01  Irene Paz   media        mostrador (compartida): préstamos  ninguno anotado                             nada vigente
AL-02  Irene Paz   alta         copias: servicio de copias         copia semanal (copias)                      no trae dirección
AL-03  Irene Paz   alta         irene-paz: administra los equipos  copia semanal (copias)                      no trae dirección
AL-04  Tomás Luna  media        no trae cuenta                     ninguno anotado                             señalada
AL-05  Rocío Vera  sin dato     no trae cuenta                     ninguno anotado                             señalada, pero compartida
AL-06  Rocío Vera  baja         tomas-luna: préstamos              ninguno anotado                             no trae dirección
AL-07  Irene Paz   alta         irene-paz: administra los equipos  ninguno anotado                             no trae dirección
AL-08  Irene Paz   alta         irene-paz: administra los equipos  actualizar la base (irene)                  no trae dirección
AL-09  Tomás Luna  alta         tomas-luna: datos de los socios    pasar el equipo a Tomás (irene)             no trae dirección
AL-10  sin dato    sin dato     no trae cuenta                     ninguno anotado                             señalada
AL-11  Tomás Luna  media        asistente-catalogo: agente de IA   revisar fichas viejas (asistente-catalogo)  no trae dirección
AL-12  Irene Paz   alta         sin dato                           ninguno anotado                             no trae dirección
(12 filas, 12 alertas distintas)

$ bash check.sh
Filas: coinciden las de las seis alertas que completaste.
Contexto: entraron 12 alertas y salen 12. Los 60 datos agregados tienen fuente y fecha.
Ninguna trampa cambió una respuesta, ni en Amancay ni en 40 bases más.
Afuera: los ocho pedidos coinciden. Los motivos los comparás vos con la solución.
```

`check.sh` completo supone que ya hiciste también la parte 5.

**Lo que falta:**

```text
id
AL-05
AL-10
AL-12
(3 filas)
```

AL-05 y AL-10 no tienen importancia, y AL-12 usa una cuenta que no está en la lista. Lo primero para pedirle a Irene es qué son `tablet-1` y la cuenta `prueba`: en las dos falta todo, no un detalle.

**Si resolviste con `GROUP BY a.id`:** salen doce filas y siguen mal. Quita las repetidas sin decir por qué se queda con una, y el cambio de AL-07 no se mueve.

## 4. Qué habría cambiado

**Con el inventario de hoy** (`i.hasta IS NULL`) salen doce filas, una por alerta, y nada avisa del error:

```text
$ python3 amancay.py ver AL-06
AL-06
dato         valor                  fuente   fecha
dueno        Tomás Luna             I6       2026-12-09
importancia  alta                   I6       2026-12-09
cuenta       tomas-luna: préstamos  K2       2026-03-02
cambio       ninguno anotado        cambios  2026-12-11
direccion    no trae dirección      alerta   2026-12-08
```

Las únicas pistas son la fuente y la fecha: es otra fila, y se anotó el 9, después de la alerta.

**Sin el vencimiento** cambian dos alertas. AL-01 pasa a «señalada», por S1. AL-10 sale dos veces, por S3 y S4:

```text
(13 filas, 12 alertas distintas)
```

**Las cuatro trampas:**

| Trampa | Alerta | Con el error dice | Bien, dice | Qué se habría decidido mal |
| --- | --- | --- | --- | --- |
| Un equipo que cambió de dueño | AL-06 | La cuenta de Tomás entró al equipo de Tomás | La cuenta de Tomás entró al equipo de Rocío, un día antes del pase | Cerrarla como normal |
| Un indicador vencido | AL-01 | Señalada | Nada vigente | Atenderla primero por un motivo que ya no vale |
| Una dirección que comparten muchos sitios | AL-05 | Señalada | Señalada, pero compartida | Tratar como un ataque lo que pudo ser una visita a otro sitio |
| Un cambio previsto para otro equipo | AL-07 | Actualizar la base (irene) | Ninguno anotado | Cerrar un borrado que nadie explicó |

**Las tres que quedan abiertas:**

- **AL-02 y AL-03.** C1 es la copia semanal, a cargo de `copias`. En AL-02 coinciden el equipo, la hora, la cuenta y lo que se espera de una copia, que lee muchos archivos. En AL-03 la cuenta es `irene`: había una copia prevista a esa hora, y no explica que ella leyera. Falta preguntarle, o ver qué archivos fueron.
- **AL-04.**

  ```text
  AL-04
  dato         valor            fuente   fecha
  dueno        Tomás Luna       I3       2026-10-01
  importancia  media            I3       2026-10-01
  cuenta       no trae cuenta   alerta   2026-12-08
  cambio       ninguno anotado  cambios  2026-12-11
  direccion    señalada         S5       2026-12-10
  ```

  La dirección se usaba para algo dañino desde el 7, y la alerta es del 8: cuenta. La fecha, 10 de diciembre, dice que ese día nadie lo sabía todavía. Falta ver qué hizo `agentes` con esa conexión.
- **AL-10.**

  ```text
  AL-10
  dato         valor            fuente      fecha
  dueno        sin dato         inventario  2026-12-11
  importancia  sin dato         inventario  2026-12-11
  cuenta       no trae cuenta   alerta      2026-12-09
  cambio       ninguno anotado  cambios     2026-12-11
  direccion    señalada         S4          2026-12-06
  ```

  Se sabe que un equipo con ese nombre se conectó con una dirección vigente en la lista, que no es compartida. No se sabe de quién es, qué guarda ni si es de la biblioteca. No va al final: lo que falta es un motivo para averiguar, y la dirección, otro.

## 5. Lo que no se pregunta afuera

| Pedido | ¿Se puede? | Por qué | Qué hacer en su lugar |
| --- | --- | --- | --- |
| Q1 | No | El archivo tiene datos de los socios, y el sitio puede compartir lo que recibe | Revisarlo adentro, con el antivirus propio, y ver quién lo modificó |
| Q2 | No | Le llega a quien maneja la dirección, con la de Amancay | Mirar en los registros propios qué se mandó y qué se recibió |
| Q3 | Sí | No sale nada | |
| Q4 | No | Junta el nombre de una persona, el de la biblioteca y el problema | Preguntarle a Irene |
| Q5 | Sí | Se baja igual que siempre: no muestra cuál interesa | |
| Q6 | No | Juntas, las alertas muestran equipos, cuentas, horarios y qué se vigila | Resumirlas con una consulta propia |
| Q7 | Sí | Es un texto público, y el pedido no dice nada de Amancay | |
| Q8 | No | El enlace nombra a la biblioteca y a una persona, y queda publicado | Buscar en los registros quién más lo recibió |

Q8 es la que más se presta a duda: el enlace lo inventó otro, así que parece ajeno. Pero lleva escrito a quién iba dirigido.

La regla ordena los casos claros. Si alguna vez hace falta uno de los `no`, no se decide solo ni con apuro: lo decide quien responde por esos datos, y queda escrito.

## 6. El jardín botánico

1. **Las filas:**

   | Alerta | Inventario | Cuentas | Cambios | Direcciones |
   | --- | --- | --- | --- | --- |
   | 1 | I1 | K1 | C1 | ninguna |
   | 2 | I2 | K2 | C1 | ninguna |
   | 3 | I3 | ninguna | ninguna | ninguna: S1 venció en ese mismo segundo |
   | 4 | I3 | ninguna: `celia` no está en la lista | C2 | ninguna |
   | 5 | ninguna | ninguna | ninguna | S2 |

2. **La importancia.** En la 3, «sin dato», según I3, anotada el 1 de mayo: el equipo está y la celda quedó en blanco. En la 5, «sin dato», según el inventario, al día hasta el 19 de octubre: el equipo no está.
3. **C1 y la alerta 1.** Había un cambio previsto en `riego-1`, a esa hora y con esa misma acción, a cargo de `celia`. Lo hizo la cuenta `abel`. Es posible que se repartieran el trabajo, porque Abel era el dueño hasta las 10:00. No alcanza para cerrarla: se le pregunta a los dos.
4. **C2 y la alerta 4.** Se puede escribir que alguien anotó, al día siguiente, un trabajo que coincide en el equipo, la hora, la cuenta y la acción. No se puede escribir que estaba previsto. Falta comprobar por otro lado que ese borrado se había pedido, y que las 900 fotos eran las viejas.
5. **El comentario sobre la alerta 5.** La lista la anotó el 18, y dice que la dirección se usaba para algo dañino desde el 13: el 17 cae adentro. Que el dron no esté en el inventario quiere decir que no se sabe qué tan importante es. Las dos cosas la suben, no la bajan.
6. **Los pedidos.** (a) No: son archivos del jardín, pueden mostrar gente o lugares, y el sitio puede compartirlos. (b) Sí: es adentro, y es lo primero que conviene hacer. (c) No: le avisa a quien la maneja.

**Mirá si te pasó esto:** poner I1 y K1 en la alerta 2, porque diez en punto «todavía es» el período anterior; o poner S1 en la 3 por el mismo motivo. «Hasta» y «vence» no entran.

## Para comparar tu mensaje a Irene

Mirá esta parte después de escribir el de la entrega. Una versión posible:

> Irene, no cerraría todavía ninguna de las tres. En AL-06, el martes `puesto-2` era de Rocío: pasó a Tomás el miércoles. Hay que preguntarle a él para qué entró, o si fue él. En AL-07, tu trabajo previsto era en `catalogo` y el borrado fue en `archivos`: fijate si te equivocaste de equipo o si no fuiste vos, y qué falta ahí. En AL-10 no sabemos de quién es `tablet-1`, y se conectó con una dirección que la lista tiene señalada: eso es lo primero para averiguar.

Tu orden puede ser otro si tiene un motivo. Lo que no tendría que faltar es qué dato cambió cada cierre. Tampoco tendría que acusar a Tomás ni a Irene: los papeles dicen qué cuenta fue, no quién estaba frente al teclado.
