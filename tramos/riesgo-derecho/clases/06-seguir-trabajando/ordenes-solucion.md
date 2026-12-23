# Solución: la inscripción tiene que volver

## 1. Las dos guías

1. La base de datos (*Database Server*), con 12 horas. Sí: el MTD más corto de la figura es de 30. La figura aclara que los tiempos son inventados.
2. El RPO. Habla de hasta qué momento se pueden recuperar los datos.
3. Porque después de la falla lleva tiempo procesar los datos pendientes, y ese tiempo se suma.
4. No se usan equipos ni otros recursos: solo se conversa.
5. Que estén íntegras (RC.RP-03), es decir, que no estén dañadas ni alteradas.
6. La que dice qué sistemas guardan y procesan la información. También vale la que dice cuán crítico es cada recurso.

## 2. Dos órdenes

| | Identidad | Base | Plataforma | Carga | Correo | Inscripción | ¿8 horas? |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Correo al final | 18:00 | 21:00 | 23:00 | **01:00** | 02:00 | **9 h** | No |
| Correo después de identidad | 18:00 | 22:00 | 00:00 | **02:00** | 19:00 | **10 h** | No |

El correo también se puede poner después de la base o entre la plataforma y la carga: siempre da 10 horas.

1. **No.** Identidad, base, plataforma y carga se esperan una a la otra: 2 + 3 + 2 + 2 = 9. Ordenar bien saca lo que sobra en el medio, pero no achica la cadena.
2. **A las 6 horas**, porque la carga lleva 2. En el mejor orden, la plataforma vuelve a las 7. Quien para la cuenta ahí dice «llegamos con una hora de sobra», y no es cierto.

## 3. Mirar para atrás

Ese martes, de las 3 a las 16: **13 horas**. En el peor caso, **hasta 24**: una falla justo antes de la copia siguiente. No cumple en ninguna de las dos cuentas.

Con esa copia, una falla a las 6 habría perdido 3 horas. Eso no quiere decir que el plan cumpla: dependería de la hora.

## 4. Tres mejoras

| Mejoras | Vuelve en | Ese martes | Peor caso | ¿Los dos? |
| --- | --- | --- | --- | --- |
| A | 9 h | 1 h | 4 h | No: tiempo |
| B | 7 h 30 | 13 h | 24 h | No: datos |
| C | 9 h | 13 h | 24 h | No: ninguno |
| **A + B** | **7 h 30** | **1 h** | **4 h** | **Sí** |
| A + C | 9 h | 1 h | 4 h | No: tiempo |
| B + C | 7 h 30 | 13 h | 24 h | No: datos |
| **A + B + C** | **7 h 30** | **1 h** | **4 h** | **Sí** |

1. Cumplen A + B y las tres juntas. La más chica es **A + B**: con ella en marcha, C no hace falta para estos dos límites.
2. Ninguna alcanza sola. A arregla los datos y B, el tiempo. C no arregla ninguno: en el mejor orden, el correo ya estaba después de la carga. Sirve para otra cosa: el correo vuelve a las 3 horas y no a las 10.
3. Sirve cualquier mejora que le saque al menos 1 hora a la cadena. Por ejemplo, que dos personas se repartan la carga y lleve 1 hora: 2 + 3 + 2 + 1 = 8, justo. O que los pedidos se anoten en una planilla que después se importe. Tu suma tiene que decir de dónde sale el tiempo nuevo: «vamos a ir más rápido» no es una mejora hasta que alguien lo mide.

**Lo que esta cuenta no muestra:** si las horas de la tabla son ciertas. Salvo la de B, la ficha no dice que alguien las haya medido.
