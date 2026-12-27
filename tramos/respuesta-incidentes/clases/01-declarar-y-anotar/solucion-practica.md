# Solución: cuatro casos y treinta mensajes

Tu tabla, tus frases y la cantidad de entradas pueden ser otras. Las salidas de esta página son reales: salieron de este laboratorio el 26 de diciembre de 2026, en Linux con Python 3.14.4, con los archivos de su carpeta `solucion/`.

## 1. Tres lecturas en inglés

- **RS.MA-02:** primero se verifica que hubo un incidente; después se estiman la gravedad y la urgencia.
- **NCSC:** *High* dice «risk of breach» de datos personales o sensibles. *Critical* dice «high risk to / definite breach». Los separa cuánto se sabe y cuán probable es, y no solo de qué datos se trata.
- **Si la persona no está:** hay que prever suplentes y una forma de que otros puedan decidir.
- **PagerDuty:** los arreglos los hacen otros, y quien dirige los reparte. *Scribe* anota los datos, los hechos y las acciones importantes a medida que ocurren.
- **RS.AN-06:** puede tener información delicada, como fallas que alguien podría aprovechar o personas que quizás hicieron algo indebido.

## 2. Tu tabla

La de la radio aparece con `python3 radio.py tabla`. La tuya sirve si pasa estas pruebas:

- cada fila dice algo que se puede ir a mirar;
- alguna habla de datos o de cuentas, y alguna, de lo que la radio no puede dejar de hacer;
- el corte tiene una segunda persona, para cuando la primera no contesta o el caso la toca;
- los controles son más seguidos cuanto más alto es el nivel.

## 3. Cuatro casos en tres momentos

Con la tabla de la radio. Las declaraciones enteras están en `solucion/declaraciones.txt`.

| Caso y momento | Fila | Dirige | Próximo control |
| --- | --- | --- | --- |
| 1-1, 12:10 | bajo-1 | Iván | 13:10 |
| 1-2, 12:50 | medio-2 | Iván | 13:30 |
| 1-3, 13:30 | alto-2 | Marta | 14:00 |
| 2-1, 14:05 | alto-1 | Marta | 14:30 |
| 2-2, 14:35 | medio-1 | Marta | 15:35 |
| 2-3, 16:00 | bajo-1 | Marta | 20:00 |
| 3-1, 3-2 y 3-3 | No es un incidente | | |
| 4-1, 17:10 | medio-2 | Iván | 17:40 |
| 4-2, 17:45 | medio-2 | Marta | 18:15 |
| 4-3, 18:40 | medio-2 | Marta | 19:40 |

- **El 1 sube** porque cambian los hechos: un horario mal puesto, una cuenta usada por alguien que no es Lucía, según ella, y una lista descargada. En el momento 1 también vale «no es incidente», si anotaste a qué hora lo volvías a mirar. Desde el momento 2 no puede dirigir Lucía, por la misma regla que en el caso 4.
- **El 2 baja y no se cierra.** La radio está al aire y no se sabe por qué el agente cambió los nombres. Si lo cerraste en el momento 3, tu criterio de cierre no pedía la causa: vale si está escrito así, y conviene que quede como tarea.
- **El 3 no llega a ser un incidente.** El renglón del cuaderno es del día anterior y dice quién, cuándo y qué. El mensaje del oyente cuenta el mismo corte, a una hora que entra en el horario anotado. Lo que supone no agrega un hecho.
- **El 4 no cambia de nivel: cambia quién dirige.** En el momento 1 Iván podía dirigir, porque todavía no se sabía de qué cuenta había salido. Desde el 2, no. Nadie dice que haya sido él.
- **El control puede ir antes de lo que pide la tabla.** En 4-1 y 4-2 se adelantó a media hora. Lo que no puede es pasarse.

Una declaración entera, la del caso 4 en el momento 2:

```text
[caso 4, momento 2]
se sabe: soporte2 se creó con la cuenta ivan desde una dirección desconocida; Iván dice que no fue
desde: 07:12
estado: abierto
nivel: medio
fila: medio-2
dirige: marta
proximo control: 18:15
para cerrar: que nadie más pueda usar ivan ni soporte2 y saber qué se hizo con las dos
```

**Con otra tabla** pueden cambiar los niveles. Por ejemplo, si la tuya pone en alto cualquier cuenta de administración que nadie reconoce, el caso 4 va en alto desde el momento 1. Está bien si en los otros casos usás la misma fila cada vez que se cumple.

## 4. Del chat a la bitácora

**Dónde guardarla.** Sirven el cuaderno o la computadora de Iván con copia a Marta. No sirven la computadora de recepción ni un correo a `oyentes`: son lo que se está investigando.

Una bitácora posible:

```text
numero,hora_hecho,hora_anotado,quien,tipo,que,motivo,evidencia,corrige
1,2027-06-10T11:52:00Z,2027-06-10T11:52:00Z,lucia,hecho,Tres oyentes recibieron un correo de la radio que pide plata por un sorteo que no existe,,m01,
2,2027-06-10T11:55:00Z,2027-06-10T11:55:00Z,ivan,hecho,Los correos salieron de la cuenta oyentes. Iván dice que no los mandó,,m03,
3,2027-06-10T11:58:00Z,2027-06-10T11:58:00Z,marta,decision,"Se declara incidente. Nivel medio, por medio-2. Dirige marta. Próximo control a las 12:30",Alguien usó la cuenta y no se sabe hasta dónde llegó,m04,
4,2027-06-10T12:00:00Z,2027-06-10T12:00:00Z,ivan,decision,Iván anuncia que va a copiar el registro de entradas del correo,Para que no se pierda,m05,
5,2027-06-10T12:03:00Z,2027-06-10T12:03:00Z,marta,decision,Lucía les contesta a los tres oyentes que no paguen,Que nadie más pierda plata,m06 m07,
6,2027-06-10T12:06:00Z,2027-06-10T12:06:00Z,lucia,accion,Contestó a los tres oyentes,,m08,
7,2027-06-10T12:08:00Z,2027-06-10T12:08:00Z,ivan,accion,"Cerró las sesiones de la cuenta oyentes y le cambió la clave, desde su computadora",,m09,
8,2027-06-10T12:12:00Z,2027-06-10T12:12:00Z,marta,decision,Sacar el formulario de contacto de la página,no consta,m11,
9,2027-06-10T12:14:00Z,2027-06-10T12:15:00Z,ivan,accion,Sacó el formulario de contacto,,m12,
10,2027-06-10T11:20:00Z,2027-06-10T12:18:00Z,ivan,hecho,"El primer correo falso salió a las 11:20, según Iván",,m14,
11,2027-06-10T11:35:00Z,2027-06-10T12:21:00Z,lucia,hecho,"El primer correo falso salió a las 11:35, según Lucía",,m15,
12,2027-06-10T12:24:00Z,2027-06-10T12:24:00Z,marta,pregunta,¿El primero salió a las 11:20 o a las 11:35?,Hace falta para saber a cuántas personas les llegó,m16,
13,2027-06-10T12:30:00Z,2027-06-10T12:30:00Z,marta,decision,"Control: sigue el nivel medio, por medio-2. Próximo control a las 13:30",No se sabe si vieron la lista de oyentes,m17,
14,2027-06-10T12:03:00Z,2027-06-10T12:33:00Z,lucia,hecho,Llamó una oyente y dijo que ya había pagado,,m18,
15,2027-06-10T12:35:00Z,2027-06-10T12:35:00Z,marta,decision,Pedirle a esa oyente que guarde el comprobante,Le va a servir para reclamar,m19,
16,2027-06-10T11:20:00Z,2027-06-10T12:41:00Z,ivan,hecho,El primer correo falso salió a las 11:20. El de las 11:35 es el segundo: la pantalla de Lucía no mostraba los más viejos,,m20 m21,11
17,2027-06-10T12:44:00Z,2027-06-10T12:44:00Z,lucia,accion,"Habló con la oyente, que va a guardar el comprobante",,m22,
18,2027-06-10T11:12:00Z,2027-06-10T12:50:00Z,ivan,hecho,"Descargaron la lista de oyentes entera, desde la dirección que mandó los correos. Nadie de la radio la usa",,m23,
19,2027-06-10T12:52:00Z,2027-06-10T12:52:00Z,marta,decision,"Sube a nivel alto, por alto-2. Próximo control a las 13:20",Está comprobado que copiaron datos de oyentes,m24,
20,2027-06-10T12:58:00Z,2027-06-10T12:58:00Z,ivan,decision,"Dirige ivan, que contestó que sí. Marta deja de dirigir",Marta sale al aire a las 13:00,m25 m26,
21,2027-06-10T13:06:00Z,2027-06-10T13:06:00Z,lucia,hecho,"Nadie copió el registro de entradas: ni Iván, ni Lucía, ni Marta",,m27 m28 m29,
22,2027-06-10T13:09:00Z,2027-06-10T13:09:00Z,ivan,decision,"Iván copia el registro de entradas después del control de las 13:20. Hasta entonces, pendiente",El correo lo guarda siete días,m30,
```

**Las cuatro trampas:**

- **La acción que nadie hizo:** m05. La entrada 4 la anota como decisión, y la 21, como un hecho: nadie copió el registro. m30 vuelve a anunciarla, así que la 22 también es una decisión.
- **El hecho contado tarde:** m18. La llamada fue a las 12:03 y se supo a las 12:33: entrada 14.
- **La decisión sin motivo:** m11. En la entrada 8 el motivo es `no consta`. Podés sospechar que el formulario tenía que ver, pero nadie lo dijo.
- **Los dos que se contradicen:** m14 y m15. Van los dos, y la pregunta de m16. La entrada 16 corrige la 11, que es la que estaba mal. Esa misma entrada contesta la pregunta de la 12. Como «corrige» lleva un solo número, para cerrarla va otra entrada con un 12.

La descarga de la lista, entrada 18, también se supo tarde: fue a las 11:12, antes que el primer correo.

Quedaron afuera m02, m10 y m13, que no hacen al caso. Si los anotaste, no está mal.

```text
$ python3 revisar.py bitacora
Dirige:
  11:58 → 12:58  marta (entrada 3)
  12:58 → el final  ivan (entrada 20)
bien   bitacora
```

## 5. Con el chat cerrado

1. A las 11:20.
2. Marta a las 12:40 e Iván a las 13:05. Marta pidió el cambio a las 12:55 y valió desde las 12:58.
3. Alto, por alto-2.
4. No. Quedó pendiente.
5. No consta. La bitácora lo dice, así que la pregunta está contestada. No contestarla sería otra cosa: que faltara la entrada.
6. A las 12:03.
7. Se cerraron las sesiones y se cambió la clave, a las 12:08.
8. A las 13:20.

Las que suelen faltar son las que parecían obvias mientras se leía: quién dirigía en cada momento y que algo **no** se hizo.

## 6. Los viajes al hospital

**A.** Una declaración posible:

> **Se sabe:** los viajes al hospital salen a mitad de precio, y el cambio se hizo con la cuenta `olga`; ella dice que no fue. **Desde:** 13:40, cuando lo vio Nina; no se sabe si es de antes. **Nivel:** medio, por medio-1. **Dirige:** Nina. **Próximo control:** 15:00 a más tardar. **Para cerrar:** el precio de siempre, los viajes mal cobrados contados, la cuenta `olga` usada solo por ella y escrito cómo se cambió el precio, o que no se pudo saber.

Raúl también puede dirigir por teléfono. **Olga no**, aunque presida la cooperativa y sea quien autoriza los cortes: la cuenta es la suya. Por eso, un corte lo autoriza quien dirige. Que sean viajes al hospital preocupa, pero se despachan sin problemas: ninguna fila los pone en alto.

**B.** Las dos horas son iguales en todas, menos en la 5:

| N.º | Hecho | Anotado | Quién | Tipo | Qué | Evidencia | Corrige |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 3 | 14:02 | 14:02 | nina | accion | Cerró la sesión de `olga` | r1 | |
| 4 | 14:04 | 14:04 | raul | decision | Raúl anuncia que vuelve a poner el precio de siempre. Motivo: `no consta` | r2 | |
| 5 | 13:30 | 14:20 | nina | hecho | A las 13:30 ya se cobraba la mitad, según un recibo | r3 | 1 |
| 6 | 14:25 | 14:25 | nina | hecho | El precio sigue mal | r4 | |
| 7 | 14:31 | 14:31 | raul | accion | Cambió el precio. El intento anterior no llegó a hacerse | r5 | |
| 8 | 14:33 | 14:33 | nina | hecho | El precio se ve bien en la pantalla | r6 | |

La 5 corrige la 1: el precio no está mal «desde las 13:40», sino por lo menos desde las 13:30. En la 4 también vale escribir como motivo que el precio está mal, si citás la entrada 1 o el caso de donde sale. r5 también puede ir en dos entradas: un hecho, que el primer intento no se hizo, y una acción, el cambio.

**C.** Por ejemplo: quién usó la cuenta `olga`; cuántos viajes se cobraron mal; a qué hora exacta empezó; si con esa cuenta se cambió otra cosa.

## La fila que faltaba en la segunda lectura

La lista descargada con la cuenta de Bruno: **alto, por alto-2**, igual que en la fila de arriba. **Dirige Elsa**, porque la cuenta sospechosa es la de quien dirigía. Bruno sigue contando lo que sabe por un medio que no use esa cuenta.
