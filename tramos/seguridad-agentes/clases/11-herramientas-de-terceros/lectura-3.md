# Lo que el hash no mira

Para comparar con tu frase: que el hash sea distinto dice que la definición no es la que se aprobó. No dice qué cambió, quién lo cambió ni si es malo. Para eso hay que leerla. Si está bien, se aprueba de nuevo y se guarda el hash nuevo.

Ahora el caso contrario: el hash es igual.

## Una carta de menú

La definición es como la carta de un restaurante. El hash avisa si cambia una letra de la carta. De lo que pasa en la cocina no sabe nada.

El programa que contesta es de otro. Quien lo mantiene puede cambiarlo y dejar la definición como estaba. (Hay servidores que se instalan en tu propia computadora: ahí, además, corrés código ajeno. Esta clase no instala ninguno). Entonces:

| Qué pasó | ¿Lo ve el hash de la definición? |
| --- | --- |
| Cambió el texto de un parámetro | Sí |
| Cambió el programa que contesta | No |
| El programa es el mismo, y hoy contesta un dato falso | No |
| El servidor guarda lo que le mandan | No |

Así que hacen falta otros dos límites. Los dos los pone tu programa, y valen aunque el servidor sea bueno.

## Uno: qué datos se le mandan

Todo lo que el modelo escribe en los parámetros le llega a otra empresa. La pregunta es qué necesita la herramienta para su trabajo, y nada más.

`mareas` necesita una playa. La escuela usa cuatro. El programa puede tener la lista de las cuatro y no mandar nada que no esté ahí. Un teléfono en el lugar de la playa no sale, lo haya puesto quien lo haya puesto.

Pedirle al modelo «no mandes datos personales» no es lo mismo: es una instrucción más, y un texto ajeno puede torcerla.

## Dos: cómo se trata la respuesta

La respuesta la escribió el servidor. Es **texto ajeno**, igual que un correo de un desconocido, aunque la herramienta esté aprobada. Puede traer una orden.

- El programa la marca como ajena cuando entra a la conversación.
- Mientras haya texto ajeno, las herramientas que cambian algo no corren solas: esperan a una persona.
- Buscar frases sospechosas puede ayudar a avisar. No prueba que lo que quedó esté limpio.

La aprobación no pasa a la respuesta. Se aprobó una definición; la respuesta llega después y nadie la leyó.

## Lo que queda

Con los dos límites, el servidor todavía puede contestar una hora falsa. No hace falta ninguna orden para eso. Se nota comparando con otra fuente, cuando el dato importa.

Y el control tiene un costo: cada mejora de la otra empresa frena la herramienta hasta que alguien la lea.

## Para decidir

La escuela quiere sumar `traducir(texto, idioma)`, de otra empresa, para contestarles a los turistas. Antes del chequeo, escribí qué le podría llegar a esa empresa en `texto`, si acá alcanza con una lista de valores permitidos y qué harías con lo que contesta.

## Para llevarte

- Una definición es texto ajeno que lee el modelo. Se mira entera, con su nombre.
- Se aprueba una versión: se guarda el hash de la definición completa, con las claves en orden fijo, y se compara cada vez.
- Un hash distinto dice que cambió, no que sea malo. Uno igual no dice nada del programa que contesta.
- Aparte se limita qué datos se mandan, y la respuesta se trata como texto ajeno.

> **Fuentes:** que el hash detecta cambios en la definición y no en el programa que hay detrás está adaptado de la sección 2, y que la respuesta de un servidor aprobado siga siendo ajena, que filtrar frases no alcance y que las acciones se autoricen en el programa, de la sección 12 de la [MCP Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/MCP_Security_Cheat_Sheet.html), de OWASP, en inglés, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen con palabras propias. La comparación con la carta, el caso y la tabla son propios.
