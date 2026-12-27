Una empresa que retapiza sillones quiere un agente que redacte presupuestos. Calculás cuánto cambia de verdad, armás los gastos del año sin que ningún mes quede en rojo, escribís cómo se va a medir y, con los datos en la mano, decidís si se sigue pagando.

- **Ayuda permitida: documentación.** Valen las lecturas de las clases 12 a 14, una calculadora y una hoja de cálculo. El asistente es optativo y entra recién cuando terminaste.
- **Dónde se hace.** En papel o en un archivo tuyo. Todo lo que hace falta está en esta página: no hay que instalar nada ni tener una cuenta.
- **A tu ritmo.** Podés cortar entre una parte y otra, y no hay límite de intentos.

## El caso

Caso ficticio, con números inventados. Los montos van sin moneda y ya están todos a precios de la misma fecha. Una empresa retapiza sillones y butacas en dos talleres, Molino y Puente. Quien quiere retapizar algo pide un presupuesto. Un **agente** es acá un programa de IA que hace un paso solo. Esto es todo lo que se sabe:

**El proceso en Molino**

1. Entran 60 pedidos de presupuesto por día. Cada uno pasa por cuatro personas, en este orden, y lo que un paso termina llega al siguiente ese mismo día:

| Paso | Cuánto puede por día |
| --- | --- |
| Recibir y medir | 90 |
| Redactar | 35 |
| Revisar | 240 minutos, a 5 minutos cada uno |
| Enviar | 150 |

2. Un agente redactaría 300 por día. En una prueba con textos de verdad, revisar uno suyo llevó **6 minutos**.
3. Con una **ayuda para revisar**, otra persona suma 60 minutos de revisión por día.
4. Las cuatro personas cuestan 2100 por mes y siguen cobrando lo mismo. El mes tiene 20 días de trabajo. El agente cuesta 250 por mes y la ayuda, 200.
5. Quien vende el agente escribe: «Redacta más de ocho veces más rápido. Van a enviar ocho veces más presupuestos y a gastar menos».

**La plata del año**

6. Hay 12 000 para el año: 6000 llegan el 1 de enero y 6000 el 1 de julio. No hay ahorros ni crédito, y ningún mes puede terminar en negativo.
7. De los primeros 6000 se apartan 600 como reserva, para reponer algo que se rompa y no pueda esperar. No se usan para elegir.
8. Estos son los pedidos. El beneficio es lo que se espera ganar o ahorrar en el año:

| Pedido | Pago inicial | Pago mensual | Beneficio, mínimo a máximo | Condición |
| --- | --- | --- | --- | --- |
| A. Agente que redacta, en Molino | 800 en enero | 250 desde enero | 6800 a 12 000 | No sirve sin B |
| B. Ayuda para revisar, en Molino | | 200 desde enero | 0 por su cuenta | |
| C. Copias de seguridad de los contratos | 600 en marzo | 50 desde marzo | 0 | Obligatorio: lo pide un contrato firmado |
| D. Máquina de cortar tela | 1500 en mayo | | 1900 a 2600 | Solo se consigue en mayo |
| E. Avisos automáticos a clientes | 300 en enero | 100 desde enero | 1700 a 2300 | |
| F. Fotos y medidas desde el teléfono | 900 en julio | 150 desde julio | 2000 a 3100 | |

9. Cada pedido se hace entero o no se hace, en las fechas de la tabla. El criterio, escrito antes: gana la combinación con el **mayor mínimo** de beneficio.

**Lo que se quiere saber**

10. A veces un cliente se cansa de esperar y retira su pedido. La empresa pierde 90, en promedio, por cada pedido retirado. El mostrador de cada taller los anota todos los días, y no cobra ningún premio por eso.
11. El agente se prueba solo en Molino, desde el 1 de enero. Puente trabaja igual que siempre. Los dos talleres tienen el registro de los cinco trimestres anteriores.
12. Dirección fijó la regla: al terminar el primer trimestre, el agente se sigue pagando solo si lo que se pierde de menos por pedidos retirados, **y se le puede atribuir**, cubre los pagos mensuales de ese trimestre para tenerlo andando. Es el único beneficio que mira para esta decisión.
13. El pago inicial no se devuelve. Si se deja el agente, se deja también la ayuda.

## Qué hay que hacer

**1. El proceso.**

1. ¿Cuántos presupuestos salen hoy por día en Molino, y dónde queda la cola?
2. ¿Cuántos salen con el agente y sin la ayuda? ¿Dónde queda la cola y cuánto suma después de 10 días, si el primer día no había nada atrasado?
3. ¿Y con el agente y la ayuda?
4. Sin la ayuda, ¿desde cuántos minutos de revisión por texto se termina **menos** que hoy?
5. Separá la frase de la línea 5 en tres: «redacta más de ocho veces más rápido», «van a enviar ocho veces más» y «van a gastar menos». Contestá cada una con un número. Compará también cuánto cuesta cada presupuesto enviado, hoy y con el agente y la ayuda.

**2. El presupuesto.**

1. Elegí la combinación con el criterio de la línea 9. Mostrá el saldo de junio y el de diciembre.
2. Mostrá por qué no hay otra que cumpla y tenga un mínimo mayor. Hay una que cierra el año y promete más: nombrala y decí en qué mes falla.
3. ¿Ganaría la misma con el mayor máximo?
4. ¿Cuánto queda comprometido para el año siguiente, si todo lo elegido sigue?

**3. El plan.** Escribilo **antes** de leer la parte 4, para el agente en Molino. En ocho renglones, como mucho:

1. qué se cuenta y quién lo anota;
2. la línea de base;
3. contra qué se compara, y qué tendría que ser cierto para que la comparación valga;
4. la fecha en que se decide;
5. el resultado que haría dejar de pagar, con un número y su cuenta.

**4. Los datos.** Leelos recién ahora. Pedidos retirados por trimestre. El 6 es el primero con el agente:

| Trimestre | Molino | Puente |
| --- | --- | --- |
| 1 | 52 | 44 |
| 2 | 55 | 49 |
| 3 | 50 | 41 |
| 4 | 57 | 52 |
| 5 | 54 | 47 |
| **6, con el agente** | 37 | 42 |

1. ¿Cuánto bajó cada taller del trimestre 5 al 6? ¿Cuánto se le puede atribuir al agente?
2. ¿Cuánto cambiaba solo, de un trimestre a otro, lo que separa a los dos talleres? ¿Alcanza para atribuirle la baja?
3. Aplicá tu plan: ¿se sigue pagando? Mostrá la cuenta en plata.
4. Alguien dice: «En Molino bajaron 17. Es más que lo que pide el plan, así que sigue». Contestale en dos renglones.
5. Escribí la decisión para Dirección, en cinco renglones como mucho. Tiene que decir qué sirvió, qué no alcanzó y con qué condición vale la cuenta.

## Qué entregás

Un solo texto con las cuatro partes numeradas y tus cuentas a la vista. Si al leer los datos cambiaste el plan, dejá las dos versiones y decí por qué. No hace falta nada más.

## Comprobá tu trabajo

Usá «Compará tu solución», más abajo en esta página. Alcanza sola, sin asistente: trae las cuentas, una respuesta completa, otras que también valen y qué hace falta para que cada objetivo quede en «logrado».

1. **Abrila con tu trabajo terminado:** contiene la solución. Si querés que un asistente lo revise, hacelo antes.
2. **Compará una parte por vez.** Va en el mismo orden que la consigna.
3. **Buscá en tu trabajo** la cuenta o la frase que muestra cada cosa. Compará lo que pide cada objetivo, no las palabras del ejemplo.
4. **Si uno queda en «todavía no»,** corregí esa parte y volvé a comparar. No se promedia.

Está cumplido cuando **los cuatro objetivos quedan en «logrado»** y comprobaste un dato de cada uno. Lo decidís vos.

**Para comprobar una cuenta sin abrir la solución:**

- **La cola:** la de ayer más lo que llega hoy tiene que dar lo que sale hoy más la que queda.
- **El presupuesto:** el saldo de diciembre también sale restando del total del año todo lo que se paga y la reserva.
- **Lo atribuido:** si en Puente hubiera bajado lo mismo que en Molino, tu cuenta tiene que dar cero.

### Si querés una revisión de tu asistente

Es optativa. Te da pistas, y no decide si lo lograste ni aprueba el tramo. El texto para copiar está en «Pedile una revisión a tu asistente». Usalo antes de abrir la solución. Sirve uno gratuito.

- **Cuando te pida el trabajo,** pegá tus cuatro partes en un solo mensaje.
- **Por cada objetivo contesta** «logrado» o «todavía no», con la cuenta o la frase tuya que lo muestra. Si falta algo, te da una pista y no la solución. Corregí y volvé a pegar tu trabajo entero.

**Puede equivocarse**, también cuando suena seguro. No le creas sin mirar:

- **Buscá cada cita en tu texto.** Hacelo también cuando diga «logrado».
- **Si discute una cuenta,** hacela de nuevo. **Si discute un dato,** buscá la línea del caso.
- Si no coincide con lo que dijo, vale lo que comprobaste. Mostráselo y pedile que revise.
- Si inventa reglas, te escribe la respuesta o sigue confundido, empezá un chat nuevo o seguí sin él.

## Si te trabás

- **No sabés cuánto sale.** De cada paso sale lo menor entre lo que le llega y lo que puede. Volvé a la [lectura 1 de la clase 12](../../clases/12-un-agente-acelera-un-paso/lectura-1.md) y, para los minutos y los gastos, a la [2](../../clases/12-un-agente-acelera-un-paso/lectura-2.md).
- **Hay demasiadas combinaciones.** Empezá con todos los pedidos, mirá en qué fecha no alcanza y probá qué sacar. Volvé a la [lectura 2 de la clase 13](../../clases/13-presupuesto-que-cierra/lectura-2.md).
- **El año cierra y no ves el problema.** Mirá el saldo de junio. Volvé a la [lectura 1 de la clase 13](../../clases/13-presupuesto-que-cierra/lectura-1.md).
- **No sabés de dónde sacar el número que corta.** Dividí los pagos mensuales del trimestre por lo que vale cada pedido retirado. Volvé a la [lectura 3 de la clase 14](../../clases/14-saber-si-sirvio/lectura-3.md).
- **No sabés cuánto atribuirle.** Volvé a la [lectura 1 de la clase 14](../../clases/14-saber-si-sirvio/lectura-1.md) y, para lo que cambiaba solo, a la [2](../../clases/14-saber-si-sirvio/lectura-2.md).
- **Pasaron veinte minutos y no avanzás.** Dejalo y volvé otro día, o abrí «Compará tu solución» y leé solo la parte en la que te trabaste.

> **Fuente:** el caso, los números y las consignas son propios. Que un modelo puede presentar con seguridad algo falso está en [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), sección 2.2, en inglés.
