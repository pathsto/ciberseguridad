# Cada equipo decide con su prefijo

## Qué hace un equipo antes de mandar

Un paquete IP lleva la dirección de quien lo manda y la de quien lo recibe. **No lleva ningún prefijo.** Antes de mandarlo, el equipo tiene que decidir a quién entregárselo:

1. Toma **su** dirección, la del destino y **su** prefijo.
2. Compara los primeros bits de las dos, tantos como dice su prefijo.
3. Si son iguales, el destino está en su red: se lo entrega **directo**.
4. Si no, se lo entrega a un **router**, un equipo que une redes distintas y lo pasa a la que corresponde. Es su **default gateway**, el router por defecto que tiene configurado. Un equipo puede conocer más de un router; para esta clase alcanza con uno.

El prefijo del destino no aparece en ningún paso. El equipo no lo conoce y nadie se lo avisa.

Por eso «¿están en la misma red?» son en realidad dos preguntas: qué contesta uno y qué contesta el otro.

## Un caso resuelto: la impresora que no está de acuerdo

Caso ficticio. Tomás mira la configuración de los dos equipos. La computadora tiene `192.168.10.20/24`. La impresora, `192.168.10.200/25`.

| Decide | Su prefijo | Su red | El otro | ¿Está adentro? | Entrega |
| --- | --- | --- | --- | --- | --- |
| Computadora | /24 | de `.0` a `.255` | `.200` | Sí | Directo a la impresora |
| Impresora | /25 | de `.128` a `.255` | `.20` | **No** | A su router |

Las dos hicieron bien la cuenta. No están de acuerdo porque partieron de prefijos distintos.

¿Qué se ve desde afuera? La computadora manda el pedido directo. En este caso, el registro de la impresora muestra que lo recibió. La diferencia aparece en la respuesta:

- **Si la impresora no tiene un router configurado**, no tiene a quién darle la respuesta, y no sale. La computadora espera. Parece que falló la ida, y falló la vuelta.
- **Si tiene un router y él puede entregarla**, la respuesta llega dando un rodeo. Todo funciona, y el error de configuración queda escondido.

La cuenta dice a quién le entrega cada uno, no que el otro acepte lo que recibe. Algunos sistemas descartan un pedido si no tienen por dónde contestarlo: ahí tampoco hay respuesta, pero el corte está antes. Para saber cuál de los dos casos es, hay que mirar en el equipo que recibe.

De ahí salen dos reglas para diagnosticar. Una: mirá el prefijo **en los dos equipos**, no en uno. Otra: que se comuniquen no prueba que los prefijos coincidan.

## ¿Cuál de los dos está mal?

La cuenta no lo dice. Lo dice el **plano**: qué red se decidió que hubiera ahí. Si el plano dice `192.168.10.0/24`, hay que corregir la impresora. Si dice que hay dos redes /25, la impresora está bien y la computadora tiene mal el prefijo.

Lo normal es que todos los equipos de una red tengan el mismo prefijo. Pero es un acuerdo de quien la arma, no algo que los equipos comprueben.

El cable tampoco decide. Dos equipos enchufados al mismo switch pueden estar en redes distintas, y entonces se mandan los paquetes por un router, aunque estén al lado.

## Prefijos distintos, a veces de acuerdo

Un prefijo más largo corta más fino: su red es más chica. Eso alcanza para que discrepen sobre algunas direcciones, no sobre todas. `10.4.1.5/24` ve una red de 256 direcciones. `10.4.1.9/28`, una de 16, de `10.4.1.0` a `10.4.1.15`. Cada uno está adentro de la red que ve el otro: entre ellos se entregan directo. Con `10.4.1.100/24`, en cambio, el segundo no está de acuerdo.

## Para completar: la cámara del depósito

Caso ficticio. En un depósito, la computadora de recepción tiene `10.20.9.30/23` y una cámara, `10.20.8.7/24`. La primera fila está hecha. Completá la segunda en papel, y escribí **por qué**:

| Decide | Su prefijo | Su red | El otro | ¿Está adentro? | Entrega |
| --- | --- | --- | --- | --- | --- |
| Recepción | /23 | de `10.20.8.0` a `10.20.9.255` | `10.20.8.7` | Sí | Directo |
| Cámara | /24 | … | `10.20.9.30` | … | … |

Pista: con /23, del tercer número cuentan 7 bits y queda uno para el equipo. Las redes empiezan cada 2.

> **Fuente:** la regla que sigue un equipo para decidir si entrega directo o a un router, de §3.3.1.1, «Local/Remote Decision», del [RFC 1122](https://www.rfc-editor.org/rfc/rfc1122.html#page-47), y de §3.3.5 de [Computer Networks: A Systems Approach](https://book.systemsapproach.org/internetworking/basic-ip.html), que también dice que los equipos de una red se configuran con la misma máscara. Que un sistema puede descartar lo que recibe si no tiene una ruta hacia quien lo mandó, de `rp_filter`, en [IP Sysctl](https://docs.kernel.org/networking/ip-sysctl.html), de la documentación del kernel de Linux: depende de cómo esté configurado. Las tres solo se enlazan. Los casos, las tablas y qué se ve cuando los prefijos no coinciden son deducciones propias a partir de esa regla, no una prueba en una red.
