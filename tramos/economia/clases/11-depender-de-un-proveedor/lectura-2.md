# Cuánto cuesta irse (9 min)

Depender de un proveedor no es un problema hasta que querés otra cosa: sube el precio, cambia el servicio o cierra. Ahí importa cuánto cuesta reemplazarlo. Cuando no se puede sin un costo grande, se habla de **dependencia del proveedor** (*vendor lock-in*).

## Dos cosas que atan

Una guía del gobierno británico, en GOV.UK, separa dos tipos:

- **Por contrato** (*commercial lock-in*). El contrato es largo y rígido, y no deja cambiar cuando cambian las circunstancias. Se ve leyendo el contrato.
- **Técnica** (*technical lock-in*). El contrato te deja ir cuando quieras, pero en la práctica es difícil: nadie ofrece algo equivalente, todo está armado para trabajar de una manera o falta quien sepa hacerlo de otra. Se ve intentando salir.

Un servicio puede atar por los dos lados, por uno o por ninguno. «Es mes a mes» contesta solo la primera parte.

## Un caso resuelto

**Caso ficticio.** Una carpintería paga 80 por mes por un programa de presupuestos. Le avisan que va a costar 110. Otro programa hace lo mismo por 90. Pasarse cuesta 240, una sola vez: son las horas de sacar los datos, cargarlos y aprender.

La cuenta tiene tres pasos:

1. **Qué se compara.** Quedarse cuesta **110** por mes, no 80. El precio viejo ya no se ofrece, así que no es una opción.
2. **Cuánto se ahorra por mes.** 110 menos 90: 20.
3. **En cuántos meses se paga el cambio.** 240 dividido 20: 12.

| Mes | Quedarse, en total | Irse, en total |
| --- | --- | --- |
| 11 | 1210 | 1230 |
| 12 | 1320 | 1320 |
| 13 | 1430 | 1410 |

En el mes 12 empatan. **Conviene irse desde el mes 13**, o sea, si la carpintería va a usar el programa más de 12 meses. Si lo va a usar 10, quedarse cuesta menos aunque el precio haya subido.

La tabla comprueba la división: en el mes del empate las dos columnas tienen que dar lo mismo.

## Qué entra en el costo de irse

Lo que cuesta una herramienta llega hasta el día en que se retira. Por eso el costo de salir es parte de la cuenta:

- las horas de sacar los datos, cargarlos y comprobar que llegaron;
- las horas de aprender el programa nuevo;
- los días en que se pagan los dos, porque hay que avisar con tiempo o probar en paralelo;
- lo que el proveedor nuevo no hace y habrá que resolver de otra forma.

No entra lo que ya se pagó y no vuelve. Si la carpintería gastó 300 el año pasado en adaptar el programa viejo, esos 300 están gastados igual, se quede o se vaya.

## Un caso para completar

**Caso ficticio.** Una peluquería canina paga 60 por mes por su programa de turnos. Va a pasar a 75. Otro cuesta 63, y pasarse cuesta 180, una sola vez.

Completá en tu hoja:

- quedarse cuesta ____ por mes, porque ____;
- se ahorran ____ por mes;
- empatan en el mes ____ y conviene irse desde el mes ____;
- la comprobación: en el mes del empate, las dos suman ____.

Guardá tus respuestas para el chequeo.

> **Fuentes:** los dos tipos de dependencia son un resumen traducido de «The different types of lock-in», en [Managing technical lock-in in the cloud](https://www.gov.uk/guidance/managing-technical-lock-in-in-the-cloud), Government Digital Service, [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). La definición de dependencia del proveedor resume la introducción de [Dependencia del proveedor](https://es.wikipedia.org/wiki/Dependencia_del_proveedor), colaboradores de Wikipedia, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Los casos y las cuentas son propios.
