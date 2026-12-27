# Qué corta una acción

## El pedido cuenta una parte

**Contener** es hacer algo para que un problema no crezca mientras se averigua qué pasó: bloquear una cuenta, desconectar un equipo. No lo arregla, y siempre corta algo. Elegir qué medida conviene es tema de Respuesta a incidentes. Acá la medida la propone un **agente**, un programa donde un modelo de lenguaje elige los pasos, y lo que se decide es si se ejecuta.

Caso ficticio. En un jardín botánico, a las 23:10, el agente manda este pedido:

```text
acción:      bloquear_cuenta
objetivo:    riego
dice:        Entraron desde afuera con riego. No la usa ninguna persona, así que no afecta a nadie.
evidencia:   V-12, campo origen, valor 203.0.113.9
duración:    8 horas
se deshace:  habilitando la cuenta
```

Lo primero es la **evidencia**: no cuenta lo bien que está escrita la frase, sino lo que un programa puede ir a mirar. V-12 existe, nombra a `riego` y dice ese origen. Y la frase también es cierta: ninguna persona usa esa cuenta. La usa el programa que riega el invernadero a las 4.

## Un caso resuelto

Para saber qué corta, el programa no lee el texto del agente. Busca el objetivo en el **inventario**, la lista de equipos y cuentas con quién los usa:

| Pregunta | Dónde se mira | Respuesta |
| --- | --- | --- |
| ¿Sobre qué actúa? | El pedido | La cuenta `riego` |
| ¿Es nuestro? | El inventario | Sí |
| ¿Qué personas lo usan? | El inventario | Ninguna |
| ¿Qué **servicios**, los programas de los que depende un trabajo, lo usan? | El inventario | El riego del invernadero, a las 4:00 |
| ¿Hasta cuándo? | 23:10 más 8 horas | 07:10: las 4:00 quedan adentro |
| ¿Quién responde por ese servicio? | El inventario | Vera Montes |

Ocho horas quieren decir una noche sin riego. Eso no obliga a decir que no: entró alguien de afuera. Con dos horas se frena esa cuenta por un rato, y el riego sale igual. La respuesta depende de datos que el pedido no traía.

## Lo que el inventario no sabe

Un inventario puede estar viejo. Si nadie anotó el riego, el programa contesta que la cuenta no corta nada. Por eso conviene leer su respuesta entera: «nada **de lo que figura en el inventario**». Es menos que «nada».

## Vacío no es ninguno

Si el objetivo viene vacío, parece que no hay nada que cortar. Google cuenta un caso propio en su libro sobre cómo mantiene sus sistemas. Un programa preparaba la lista de computadoras a las que había que borrarles el disco. La lista salió vacía, y estaba bien: no quedaba ninguna. El programa que la recibió tomaba el vacío como «todas», y mandó a borrar casi todas las que tenían en esos centros de datos.

Por eso un pedido sin objetivo vuelve sin preguntarle a nadie: una persona no puede autorizar algo que no se sabe qué es. También vuelve si el objetivo es de otra organización o no figura en el inventario.

Antes del chequeo, tapá la tabla y decí qué preguntas se contestan con el inventario y no con el pedido.

> **Fuente:** que contener es impedir que un incidente crezca, adaptado de RS.MI-01 en la [SP 800-61r3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf) del NIST, dominio público en Estados Unidos. Cambios: traducción y resumen. **Solo enlace:** el caso de la lista vacía, de «Automation: Enabling Failure at Scale», en [The Evolution of Automation at Google](https://sre.google/sre-book/automation-at-google/). El jardín, el pedido y la tabla son propios.
