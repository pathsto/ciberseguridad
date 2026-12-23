# Una resolución de referencia

Tus frases pueden ser otras. Los números de las partes 3 a 8 tienen que coincidir, salvo por el redondeo. En la parte 8, tu valor límite puede ser de otro dato.

## 1. La lista y las definiciones

1. Por ejemplo: migración de datos, soporte técnico, auditorías, seguros, y desmantelamiento. Valen otros cinco de la lista.
2. De esos, la ficha tiene el desmantelamiento (retirarlo) y, en parte, el soporte, adentro del mantenimiento. No nombra auditorías ni seguros. La migración no aparece aparte: puede estar dentro de las horas para dejarlo andando, y por eso conviene preguntarlo. La línea 6 dice que no hay otros costos, así que para este ejercicio valen cero. En un caso real, por la migración preguntaría a quien lleva hoy la planilla; por el seguro, a quien lo contrató.
3. De capital: lo que se gasta al comienzo. De operación: lo que cuesta tenerlo funcionando. De mantenimiento: lo que hace falta para que siga funcionando y no aparezcan otros costos.
4. Las 60 horas, de capital. Los 40 de servidor, de operación. Las 14 horas, de mantenimiento.
5. Salir. El Green Book lo pide en otro lugar: al hablar del plazo, dice que hay que cubrir también el cierre.

Instalar y aprender entran en las del comienzo. Si pusiste «renovar», fijate en la segunda definición: la cuota se paga mientras se usa, así que es un costo de operación.

## 3. La hoja

| Programa libre | Cuenta | 36 meses | 12 meses |
| --- | --- | --- | --- |
| Dejarlo andando | 60 × 18 | 1080 | 1080 |
| Aprender | 20 × 18 | 360 | 360 |
| Servidor | 40 × meses | 1440 | 480 |
| Mantenimiento | 14 × 18 × meses | 9072 | 3024 |
| Retirarlo | 10 × 18 | 180 | 180 |
| **Total** | | **12 132** | **5124** |

| Servicio | Cuenta | 36 meses | 12 meses |
| --- | --- | --- | --- |
| Configurarlo | 8 × 18 | 144 | 144 |
| Aprender | 12 × 18 | 216 | 216 |
| Cuota del primer año | 180 × 12 | 2160 | 2160 |
| Cuota desde el mes 13 | 260 × 24 | 6240 | 0 |
| Mantenimiento | 3 × 18 × meses | 1944 | 648 |
| Salir | 40 × 18 | 720 | 720 |
| **Total** | | **11 424** | **3888** |

Todos los precios van con «pesos» y «enero». Las fórmulas que faltaban, con las celdas de la consigna:

```text
Aprender (libre):          =20*B3
Servidor:                  =40*(B1+B2)
Retirarlo:                 =10*B3
Configurarlo:              =8*B3
Aprender (servicio):       =12*B3
Cuota del primer año:      =180*B1
Cuota desde el mes 13:     =260*B2
Mantenimiento (servicio):  =3*B3*(B1+B2)
Salir:                     =40*B3
```

**Por el otro camino.** Libre: una vez, 90 horas, 1620; por mes, 40 + 252 = 292; 1620 + 292 × 36 = 12 132. Servicio: una vez, 60 horas, 1080; por mes, 234 y después 314; 1080 + 234 × 12 + 314 × 24 = 11 424.

La explicación a las 25 personas suma 450 en las dos. Sacarla no cambia la diferencia.

## 4. Qué se ve y qué no

1. El servicio, por 708.
2. Libre: 1440 en facturas y 10 692 en horas. Solo el 12 % del total llega en una factura. Servicio: 8400 en facturas, el 74 %, y 3024 en horas.
3. Elegiría el programa libre y creería que ahorra 6960.
4. Las 25 horas de explicación, 450 pesos. El servicio necesita 11 874 en total: 8400 de facturas y 193 horas de trabajo.

## 5. Doce meses

1. Cambian los que se repiten: servidor, cuota y mantenimiento. Quedan igual instalar, aprender y salir.
2. 5124 y 3888. Conviene el servicio, por 1236.
3. Daría 4044 y 3808. Instalar y salir se pagan enteros, y en el servicio el primer año tiene otra cuota.
4. Libre, 292; servicio, 314. Cada mes de más, el programa libre recorta 22 de la diferencia: de 1236 a los 12 meses se pasa a 708 a los 36.
5. 1236 ÷ 22 = 56,2 meses después del 12. A los 68 meses todavía cuesta menos el servicio, por 4 pesos. Con 69 cuesta menos el programa libre, por 18. Son casi seis años con los mismos precios y las mismas horas: es una señal, no un pronóstico.

## 6. El valor límite

1. El programa libre sin mantenimiento cuesta 12 132 − 9072 = 3060. Hasta 11 424 faltan 8364. Cada hora mensual suma 18 × 36 = 648. El límite es 8364 ÷ 648 = **12,9 horas** (12,907…).
2. Con `=8364/648` en B4, los dos totales dan 11 424. Con 12,9 el libre da 11 419,20: no hay error, es el redondeo.
3. A 12 meses: 5124 − 3024 = 2100; 3888 − 2100 = 1788; 1788 ÷ 216 = **8,3 horas** (8,277…). Con `=1788/216`, los dos dan 3888.
4. El servicio sin la cuota desde el mes 13 cuesta 11 424 − 6240 = 5184. Hasta 12 132 faltan 6948, y 6948 ÷ 24 = **289,50** por mes.
5. «Para 36 meses conviene el servicio, mientras el programa libre pida más de unas 12,9 horas de mantenimiento por mes. Estimamos 14».

El margen es de una hora por mes. Antes de firmar conviene medir esas 14 horas: por ejemplo, instalar una copia de prueba, sin contraseñas verdaderas, y anotar durante unas semanas cuánto lleva actualizarla y probar las copias. También sirve preguntar por escrito cuánto puede subir la cuota después del primer año. Valen otras formas, si miden uno de los datos que da vuelta la decisión.

Un resultado parecido no quiere decir que dé igual. Si el equipo tiene poca gente, 14 horas por mes pueden no estar disponibles aunque el total sea casi el mismo. Esa razón se escribe aparte de la cuenta.

## 7. Dos precios, dos fechas

1. 1000 × 125 ÷ 100 = 1250 pesos de agosto.
2. Resta pesos de marzo de pesos de agosto. Llevadas a agosto, X sale 1250 e Y, 1100.
3. No alcanza. El índice dice cuánto subieron los precios en general, y el de X pudo subir más, menos o nada. Hay que pedir a X un precio de agosto. Si sigue en 1000, conviene X. Si pasó de 1100, conviene Y.
4. Menos. Si la cuota no se ajusta y los precios suben, las últimas cuotas valen menos pesos de enero que las primeras. La ficha evita ese problema porque da todo en pesos de enero.

## 8. El archivo de fotos

| | A | B |
| --- | --- | --- |
| Instalar | 200 | 500 |
| Cuota | 2160 | 3120 |
| Mantener | 960 | 480 |
| Salir | 1200 + 400 = 1600 | 100 |
| **Total a 24 meses** | **4920** | **4200** |

**Conviene B, por 720.** Quien escribió mira la cuota y la instalación, y en las dos gana A. Lo que decide es la salida, que en este caso tiene fecha: a los 24 meses las fotos se van sí o sí. Además, al sumar las horas de mantenimiento, A cuesta 130 por mes y B, 150: la ventaja mensual de A es de 20, no de 40.

Si sumaste la hora mensual para abrir las copias, te da 5400 y 4680. También está bien: es igual en las dos y la diferencia no cambia. Para pedir las horas hay que sumarla.

**Con «mientras».** Sirve el valor límite de cualquier dato, si al ponerlo en la cuenta los dos totales quedan iguales. Por ejemplo:

- **Plazo.** Lo que se paga una vez es 1800 en A y 600 en B: 1200 de diferencia. A recupera 20 por mes y empata a los 60 meses, con 9600 en las dos. «Conviene B mientras se use menos de 60 meses». Acá son 24.
- **Cobro por llevarse las fotos.** A sin ese cobro cuesta 3720, y hasta 4200 faltan 480. «Conviene B mientras A cobre más de 480 por la salida». Hoy cobra 1200.
- **Cuota de B.** Hasta 4920 faltan 720, que en 24 meses son 30 por mes. «Conviene B mientras su cuota no llegue a 160».
- **Mantenimiento.** Los mismos 720 son 1,5 horas por mes: 720 ÷ (20 × 24). «Conviene B mientras mantenerlo lleve menos de 2,5 horas por mes», y ahí las dos cuestan 4920. Hoy estimamos 1. También vale del otro lado: «mientras mantener A lleve más de media hora por mes».

Hay datos sin valor límite. Con cualquier valor de la hora conviene B, porque A pide más horas y también más plata en facturas.

**Qué preguntaría:** a A, si el cobro de salida depende de cuántas fotos haya dentro de dos años; a B, si la cuota queda fija los 24 meses y en qué formato devuelve las imágenes.

No vale elegir A porque «la salida es dentro de dos años»: se paga igual, y a los 24 meses ya no se puede evitar. Sí vale decir que hay que confirmar el cobro de salida antes de firmar, porque es el dato que más pesa.
