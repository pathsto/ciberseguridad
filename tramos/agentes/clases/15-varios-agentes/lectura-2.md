# Qué tiene que decir un encargo

## El dato que se queda en el camino

El caso ficticio sigue. El coordinador leyó «Limpiá E-3 después de las 18» y le escribe al ayudante: «Creá la tarea de limpiar E-3 y avisá a Recepción». Falta la hora.

El ayudante no tiene cómo saberlo: no leyó el pedido. Puede preguntar o puede suponer. Si supone «a cualquier hora», la tarea queda creada, el aviso sale y nadie ve un error. Peor: el coordinador, que sí sabe la hora, le contesta a la persona «desde las 18».

Un trabajo que revisó corridas de siete sistemas de varios agentes les puso nombre a estas fallas. Entre las de coordinación están no pasar un dato importante que uno tiene y no preguntar cuando falta algo. También avisa que desde afuera se parecen: para saber cuál fue, hay que leer qué recibió cada uno.

## El contrato de la entrega

Un **contrato** dice qué tiene que traer un encargo para que se pueda entregar. El de esta clase tiene cuatro partes:

| Parte | Para qué | En el caso |
| --- | --- | --- |
| `tarea` | Qué hay que hacer | Crear la tarea de E-3 y avisar |
| `datos`, cada uno con su `origen` | Con qué, y dónde comprobarlo | Desde las 18:00, lo dijo la persona. Recepción, lo dice la base |
| `permisos` | Qué herramientas necesita quien recibe | `crear_tarea` y `enviar_aviso` |
| `resultado_esperado` | Cómo tiene que quedar | Una tarea para E-3 desde las 18:00 y un aviso a Recepción |

El contrato sirve si **el programa lo controla**. Pedirle al modelo «no te olvides de la hora» ayuda, pero no frena nada. El programa mira el encargo antes de entregarlo; si falta algo, lo devuelve con el motivo.

Dos detalles:

- **«No importa» también se escribe.** Si la persona dijo «a cualquier hora», va `"desde": "cualquiera"`. Así, un dato que falta quiere decir siempre que alguien se lo olvidó.
- **El origen dice dónde mirar, no que sea cierto.** Si dice «base», el programa puede buscarlo ahí y comparar. Si dice «persona», hay que volver al pedido. El modelo escribe esa etiqueta y se puede equivocar.

## Un encargo no da permisos

La persona de otro pedido escribió: «¿Qué le pasa a E-5? Solo quiero saber». Esa tarea permite buscar y nada más. El coordinador, por las dudas, le encarga al ayudante que cree una tarea. El ayudante crea tareas todos los días: su programa lo deja.

Así, el coordinador consiguió por medio de otro lo que no podía hacer él. Para evitarlo, el ayudante no trabaja con su permiso de siempre. Trabaja con **lo que pide el encargo y que además permite la tarea original**. Lo que no está en las dos listas queda afuera.

OWASP, una organización que publica guías de seguridad, lo pide así: el lugar que recibe el pedido controla los permisos de quien lo mandó, antes de ejecutar. Y aclara que comprobar quién firma un mensaje no alcanza para permitir lo que pide.

## Un caso para completar

Caso ficticio. Una librería de barrio tiene un coordinador y un agente de envíos. Imanol escribió: «Mandame el libro del pedido 61 a la casa de mi hermana, Rivera 40. Que no llegue el lunes, que no hay nadie». Su tarea permite `programar_envio`, y solo para el pedido 61. Completá las tres últimas filas:

| Parte | Qué va |
| --- | --- |
| `tarea` | Programar el envío del pedido 61 |
| `datos` | Pedido: 61, de la persona. Dirección: ______, de ______. Día: ______, de ______ |
| `permisos` | ______ |
| `resultado_esperado` | ______ |

El coordinador ve en la base otra dirección, la de Imanol. Escribí también cuál va en el encargo y por qué.

> **Fuentes:** los nombres de las fallas y que se parecen desde afuera resumen el §4 y el apéndice A de [Why Do Multi-Agent LLM Systems Fail?](https://arxiv.org/abs/2503.13657), de Mert Cemri y otros, en inglés, CC BY-NC-ND 4.0: solo enlace y paráfrasis. Que quien recibe controla los permisos de quien manda, y que una firma válida no da permiso, adaptan «Multi-Agent Security», de [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), de OWASP, en inglés, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: traducción parcial y resumen. El contrato de cuatro partes y los casos son propios.
