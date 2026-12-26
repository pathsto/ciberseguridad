# Una resolución de referencia

Tus frases pueden ser otras. Los números de las partes 2, 4, 5, 6 y 8 tienen que coincidir. En la parte 3, tu combinación puede ser distinta.

## 1. Lo que dicen las fuentes

1. Lo que una opción tiene que tener para cumplir sus objetivos. *Affordability*: que se pueda pagar.
2. Lo que exige la ley, la ética, lo que la sociedad acepta y los tiempos. A es obligatorio por un contrato, que se parece a lo legal. El mes de inicio que no se mueve es un tiempo.
3. Las dos cosas.
4. En la del saldo.

## 2. La reserva y la cuenta del año

1. Por ejemplo: «Es para reponer algo que se rompa y no pueda esperar. No es para sumar pedidos de la lista ni para gastos que ya conocemos».
2. a) Sí: no estaba previsto y las copias son obligatorias. b) No: se sabe desde enero, va en el presupuesto. c) No: es una forma de agrandar el tope sin decirlo.

| Pedido | Paga este año | Horas mínimas | Horas máximas | Pagaría el año que viene |
| --- | --- | --- | --- | --- |
| A | 3300 | 84 | 228 | 2400 |
| B | 2300 | 99 | 231 | 1200 |
| C | 3600 | 130 | 210 | 3600 |
| D | 3200 | 264 | 296 | 4200 |
| E | 1300 | 117 | 207 | 1200 |
| F | 2700 | 160 | 272 | 0 |
| G | 4900 | 150 | 220 | 6000 |
| H | 2400 | 108 | 148 | 0 |

## 3. Elegir a mano

No tiene razón. Apartada la reserva hay 22 000, no 24 000. Y aunque se gastara la reserva, septiembre terminaría en −1050.

Esta es la planilla de la mejor combinación, A, C, D, E, F y G:

| Mes | Entra | Sale | Saldo |
| --- | --- | --- | --- |
| Enero | 4000 | 1100 | 2900 |
| Febrero | | 200 | 2700 |
| Marzo | | 1100 | 1600 |
| Abril | 6000 | 1000 | 6600 |
| Mayo | | 4050 | 2550 |
| Junio | | 950 | 1600 |
| Julio | 6000 | 950 | 6650 |
| Agosto | | 3850 | 2800 |
| Septiembre | | 1450 | 1350 |
| Octubre | 6000 | 1450 | 5900 |
| Noviembre | | 1450 | 4450 |
| Diciembre | | 1450 | 3000 |

Otra combinación que cumpla las condiciones y no dé ningún negativo también está bien hecha. Lo que falta es saber si había una mejor.

## 4. Las 256 combinaciones

Salida del programa en macOS, con Python 3.14.3:

```text
256 combinaciones; 87 sirven
ACDEFG 905 a 1433 horas; saldos: [2900, 2700, 1600, 6600, 2550, 1600, 6650, 2800, 1350, 5900, 4450, 3000]
ABCDFG 887 a 1457 horas; saldos: [2900, 1400, 200, 5600, 1550, 600, 5650, 1800, 350, 4900, 3450, 2000]
ACDEFH 863 a 1361 horas; saldos: [2900, 2700, 1600, 6600, 2550, 1600, 6650, 5700, 2350, 7400, 6450, 5500]
ACDEGH 853 a 1309 horas; saldos: [2900, 2700, 1600, 6600, 5250, 4300, 9350, 5500, 1650, 6200, 4750, 3300]
```

1. Sirven 87. La mejor es **A, C, D, E, F y G**, con 905 horas. Le sigue A, B, C, D, F y G, con 887. En la hoja, O1 da 87, O2 da 905 y O3 da 887.
2. Depende de tu elección.
3. Porque **septiembre termina en −1050**. En agosto entra G y en septiembre H: 4800 en pagos iniciales, y la parte siguiente llega en octubre. En diciembre sobrarían 600.
4. La segunda llega a 1457 y la primera, a 1433. Con el criterio de los máximos ganaría la segunda, y en las 256 tampoco hay otra que la pase. Una frase posible: «Elegimos por el mínimo y ganó la que tiene el filtro E, por 18 horas. Si a todo le fuera bien, convendría el gestor B en su lugar, por 24. Están casi empatadas».

## 5. Lo comprometido

1. 200 + 300 + 350 + 100 + 0 + 500 son 1450 por mes: **17 400** para el año siguiente.
2. 22 000 menos 17 400: quedan **4600**.
3. 17 200 menos 17 400: faltan **200**, antes de sumar un solo pedido nuevo.

## 6. Junio

El saldo de junio es 1600. Hasta septiembre hay 5200, y hasta diciembre, 8800.

| Pedido | Falta, julio a septiembre | Falta, julio a diciembre | Horas mínimas, julio a diciembre |
| --- | --- | --- | --- |
| A | 600 | 1200 | 42 |
| C | 900 | 1800 | 78 |
| D | 1050 | 2100 | 198 |
| E | 300 | 600 | 78 |
| F | 0 | 0 | 120 |
| G | 3400 | 4900 | 150 |
| H | 2400 | 2400 | 108 |

No alcanza con sacar uno si se busca lo mejor. La elección es **A, C, D, F y H**: 546 horas mínimas. Se corta E, que ya corría, no empieza G y **entra H**, que en enero había quedado afuera.

| Mes | Entra | Sale | Saldo |
| --- | --- | --- | --- |
| Julio | 3600 | 850 | 4350 |
| Agosto | | 850 | 3500 |
| Septiembre | | 3250 | 250 |
| Octubre | 3600 | 850 | 3000 |
| Noviembre | | 850 | 2150 |
| Diciembre | | 850 | 1300 |

```text
128 combinaciones; 30 sirven
ACDFH 546 a 814 horas; saldos: [4350, 3500, 250, 3000, 2150, 1300]
ACDEF 516 a 804 horas; saldos: [4250, 3300, 2350, 5000, 4050, 3100]
ACEFG 468 a 802 horas; saldos: [4600, 1100, 0, 2500, 1400, 300]
ACDF 438 a 666 horas; saldos: [4350, 3500, 2650, 5400, 4550, 3700]
```

Las respuestas a las propuestas:

- **a)** Sacar F libera **0**: los 2700 ya salieron y no tiene pago mensual. Se perderían 120 horas.
- **b)** Se puede: A, C, D, E y F cierran todos los meses. Dan **516** horas, 30 menos que la elegida.
- **c)** En diciembre sobran 700, es cierto. Pero **septiembre termina en −50**.
- **d)** Son 50, y con eso se llegaría a 624 horas. Pero la reserva se apartó para otra cosa, y quedaría en 1950. Si se quiere cambiar esa regla, se escribe y se aplica a todas las combinaciones, no a la que más gusta. Antes de eso hay algo mejor para probar: la parte 7.

Lo comprometido para el año siguiente baja a 850 por mes, 10 200.

## 7. Cinco líneas, y una pregunta

1. Un ejemplo:

   > Desde julio dejamos de pagar el filtro de correos engañosos, y el agente que ordena los pedidos de ayuda no empieza en agosto.
   > Los pedidos de ayuda se siguen ordenando a mano.
   > Van a llegar más correos engañosos a las casillas; nos enteraríamos por quien avise o por la persona que revisa el registro, si el correo dejó un rastro ahí.
   > Las contraseñas compartidas siguen como hasta ahora: ese pedido no entró en enero.
   > La cuenta compara horas y no dice cuánto daño haría un correo que alguien abra.

   La tuya sirve si nombra lo cortado con su fecha, dice un riesgo concreto y admite algo que las horas no miden.

2. **Cambia la elección.** Con H en octubre entran A, C, D, E, F y H: 597 horas, 51 más que antes. H da 27 horas menos, porque corre un mes menos, y E deja de cortarse: suma 78. Los saldos son 4250, 3300, 2350, 2600, 1650 y 700. Mover un pago un mes rindió más que cualquier recorte.
3. Por ejemplo: si puede empezar otro mes, si acepta el pago inicial en dos partes o si hay una versión más chica. También cuánto aviso pide para cortar.

## 8. La pista de patinaje

Para julio a diciembre hay 3000 más 300: **3300**. Los 500 de la reserva quedan afuera. No entra más plata, así que alcanza con mirar diciembre.

| Pedido | Falta pagar | Horas, julio a diciembre |
| --- | --- | --- |
| S | 1500 | 72 a 108 |
| T | 600 | 18 a 36 |
| U | 0 | 48 a 60 |
| V | 800 | 80 a 120 |
| W | 840 | 30 a 54 |
| X | 1400 | 28 a 44 |

T va siempre y U no cuesta nada: quedan 2700 para el resto.

| Con T y U | Falta pagar en total | Horas mínimas |
| --- | --- | --- |
| **V y W** | **2240** | **176** |
| S y W | 2940 | 168 |
| S | 2100 | 138 |
| W y X | 2840 | 124 |
| S y V | 2900 | No cumple: falta W |
| S y X | 3500 | No alcanza |
| S, V y W | 3740 | No alcanza |
| V, W y X | 3640 | No alcanza |

Se corta S, quedan T y U, y empiezan V y W. En diciembre sobran **1060**. Quedan comprometidos 100 + 120 + 90, 310 por mes: **3720**.

- **«En S ya pusimos 1600».** No vuelven, se corte o no. Lo que decide son los 1500 que faltan y las 72 horas que daría.
- **«Saquemos U, que costó 1200».** Libera 0 y pierde al menos 48 horas.
- **«Y las copias, que son las que menos ahorran».** Son obligatorias por contrato: están en todas las combinaciones.
- **«Con eso sumamos V».** V no sirve sin W. Juntos piden 1640 y es cierto que V es lo que más horas da por mes.

**Dos líneas posibles.** «Desde julio deja de funcionar el ingreso con tarjeta. Si alguien entra cuando no debe, la tarjeta ya no va a dejar registro, y quizás no nos enteremos».

**Un dato que la cambiaría.** Alcanza con uno. Convendría quedarse con S y W si S diera más de 13,3 horas por mes, o sea más de 80 en seis meses. Ese número está **dentro** del rango de S, de 12 a 18. ¿Qué tan firme es, entonces? La elección gana por los mínimos, 176 contra 168, y también por los máximos, 270 contra 258: no depende de cuál de esos dos criterios uses. Pero puede dejar de ser la mejor si S rinde bien y V rinde poco. Las dos cosas son ciertas; tu respuesta vale si dice en qué se apoya. También cambiaría si V sirviera sin W: S y V darían 218 horas. O si entraran 440 más: alcanzaría para S, V y W.
