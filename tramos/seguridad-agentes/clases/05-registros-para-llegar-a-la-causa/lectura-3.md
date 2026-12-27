# Un renglón por hecho, y nada de más

Para comparar con tu tabla: sin `huella` se sabe que se leyó un texto con cierto nombre, y no qué decía ese día. Tampoco qué otras corridas leyeron lo mismo.

## Un renglón de más

Hasta acá le creímos a cada línea. Hay registros donde eso no alcanza. Caso ficticio: un camping anota en texto plano, un renglón por hecho:

```text
18:02 recepcion autoriza: abrir la barrera a la carpa 7
18:10 carpa 12 escribe: ¿Hay leña?
18:11 recepcion autoriza: abrir la barrera a la carpa 12
```

La recepción autorizó una sola vez. El tercer renglón es la segunda parte del mensaje de la carpa 12, que apretó Enter en el medio y escribió algo con la forma de un renglón. El programa copió el mensaje tal cual, y el salto de línea **cortó el renglón en dos**. A eso se le dice ***log injection***.

Mirando el archivo no se nota: el renglón falso tiene la misma forma que los verdaderos. Se nota al compararlo con otra cosa, como la lista de mensajes recibidos.

El arreglo no es buscar mensajes sospechosos. Es usar un formato que distinga lo que escribió el programa de lo que escribió otro. En **JSON**, el mensaje va entre comillas y el salto se escribe con dos caracteres, `\n`:

```text
{"hora": "18:10", "quien": "carpa 12", "que": "escribe", "texto": "¿Hay leña?\n18:11 recepcion autoriza: abrir la barrera a la carpa 12"}
```

Un hecho, un renglón. El mensaje sigue entero, y ahora se ve quién lo escribió. JSON protege la **forma** del registro. No dice que lo que cuenta el mensaje sea cierto, ni impide que alguien edite el archivo. Por eso OWASP pide además guardar los registros donde el agente no pueda cambiarlos.

## Qué guardar

El texto completo sirve para investigar, y puede traer un teléfono, una deuda o un problema de salud. El registro lo lee mucha gente y se copia. Una manera de repartirlo:

| Qué | Dónde | Para qué |
| --- | --- | --- |
| Corrida, pasos, herramienta, permiso, `visto_en`, huella | En el registro | Seguir la cadena |
| El texto completo | Aparte, con su huella como nombre, para pocas personas y por menos tiempo | Abrir el que hizo daño |
| Claves y contraseñas | En ningún lado | Nada de esto las necesita |

Dos advertencias:

- **La huella de un dato corto se adivina.** De un edificio con cuarenta unidades, alguien calcula las cuarenta huellas y encuentra la que coincide. Sirve para reconocer un texto largo, no para esconder un número.
- **La huella se guarda entera.** Con unos pocos caracteres, alguien puede fabricar dos textos distintos que coincidan. En la pantalla se puede mostrar solo el comienzo.

¿Por cuánto tiempo? No hay un número que sirva para todos. Depende de cuánto se tarda en descubrir un daño y de lo que exijan las leyes y los contratos de cada lugar. OWASP pide no borrar antes del plazo que corresponda ni guardar después.

## Para decidir

Caso ficticio. Un consultorio quiere copiar en el registro el texto completo de cada mensaje, para siempre, «por si hay que investigar». Antes del chequeo, escribí qué guardarías en su lugar y qué investigación se volvería imposible con tu cambio.

## Para llevarte

- Se va del daño al resultado, a la decisión, al texto y a su contenido. Cada eslabón necesita un campo escrito de antemano.
- El nombre dice dónde se buscó. La huella dice qué había.
- A la vista no es causa. Lo que falta se dice, no se rellena.
- Una línea JSON por hecho. El texto completo, aparte y por menos tiempo.

> **Fuentes:** qué es *log injection* y por qué conviene un formato con estructura, de «Log Injection»; qué no va directo a un registro y que los plazos se cumplen en los dos sentidos, de «Data to exclude» y «Disposal of logs», en la [Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html). Que se guarde donde el agente no pueda cambiarlo, de «Agent Monitoring», en la [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html). Las dos son de OWASP, en inglés, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen con palabras propias. El reparto, las advertencias y los casos son propios.
