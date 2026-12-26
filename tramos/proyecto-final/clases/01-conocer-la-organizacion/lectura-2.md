# Dónde cambia quién manda

## El diagrama

El inventario dice qué hay. El **diagrama** muestra qué se conecta con qué. Alcanza con cajas y flechas: cada caja es algo del inventario, y cada flecha dice qué viaja.

Sobre ese dibujo se marcan los **límites de confianza** (*trust boundaries*): las líneas donde cambia quién controla lo que llega. Lo que cruza una de esas líneas no se da por bueno solo porque llegó.

Para encontrarlos, hacele a cada flecha una pregunta: **¿quién pudo elegir lo que viaja por acá?** Si es alguien con menos control que quien lo recibe, hay un límite.

## El caso de la ludoteca, con una razón para completar

Caso ficticio, el mismo de antes. Un programa lee los correos que llegan y anota pedidos en la planilla.

```text
 persona que pide  --(1) correo-->  programa  --(2) pedido-->  planilla
                                       |
                                       +--(3) recordatorio-->  empresa de correo
```

| Flecha | ¿Quién eligió lo que viaja? | ¿Cruza un límite? |
| --- | --- | --- |
| 1 | La persona que pide: cualquiera que tenga la dirección | Sí. Entra texto ajeno |
| 2 | Parece que el programa, que es de la ludoteca | … |
| 3 | La ludoteca | Sí. Sale hacia una empresa que la ludoteca no controla |

La segunda es la que se escapa. El programa es propio y la planilla también. Pero el nombre del juego que escribe el programa salió del correo de la flecha 1. Antes de seguir, pensá por qué conviene marcarla y qué anotarías en la celda.

Un límite no es una falla. Es un lugar donde alguien tiene que comprobar algo. Todavía no preguntamos si alguien lo hace.

## Quién puede hacer qué, hoy

La tabla de accesos dice qué puede hacer cada quien **hoy**, no qué debería poder. Otra vez hay tres clases de evidencia, y a veces se contradicen:

- **La regla escrita.** «Un pedido lo aprueba Delfina». Dice lo que se quiere.
- **El código o la configuración.** Dice lo que el programa hace, si lo leíste bien y si no hay otra parte que cambie el resultado.
- **Una prueba.** Entraste con una cuenta, pediste algo y miraste qué pasó. Dice lo que pasó con esa cuenta y ese pedido.

Tres errores frecuentes:

1. **«No está el botón, así que no puede».** La página esconde el botón, pero el pedido se puede mandar igual. Decide el servidor, no el botón.
2. **«Contestó sin error, así que se hizo».** En la web, un código 303 quiere decir «andá a esta otra página». No dice si algo cambió. Eso se mira en la base.
3. **«Contestó 403, así que está protegido».** 403 quiere decir que rechazó ese pedido de esa cuenta. Otra cuenta, u otro camino hacia el mismo dato, son otra prueba.

Por eso en la tabla conviene poner filas de los dos lados: lo que una cuenta puede y lo que no. Y las filas incluyen a quien no entra por la web: el agente, que usa la base directamente, y cualquiera que pueda abrir los archivos de esa computadora.

## Hasta dónde probar

Probar un permiso es hacer un pedido con una cuenta tuya, de prueba, en tu copia, y mirar la respuesta. En esta etapa no hace falta nada más: ni adivinar contraseñas ni forzar errores. Si encontrás una puerta abierta, anotala y cerrala en el papel. El arreglo viene después.

> **Fuente:** describir las conexiones, lo que se controla y lo que no, y los servicios externos de los que se depende, adaptado del paso 2 de [A basic risk assessment and management method](https://www.ncsc.gov.uk/collection/risk-management/a-basic-risk-assessment-and-management-method), del National Cyber Security Centre del Reino Unido, [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Cambios: resumen, traducción, pregunta por flecha y ejemplo propio.
