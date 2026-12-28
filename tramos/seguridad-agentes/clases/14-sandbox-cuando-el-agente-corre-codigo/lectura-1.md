# El pedido era sumar una planilla

## Dos textos distintos

Un **agente** es un modelo que pide usar **herramientas** (*tools*) y un programa que las ejecuta. Una de esas herramientas puede ser muy amplia: «corré este código». El modelo escribe un programa, el agente lo ejecuta y lee el resultado.

Hay entonces dos textos. El **pedido**, por ejemplo «sumá los importes de la planilla». Y el **código** que salió de ahí. Una defensa que revisa el pedido mira el primero. Lo que se ejecuta es el segundo.

## Un caso resuelto

Caso ficticio. Una cooperativa de apicultores usa un agente que hace cuentas con las planillas de miel. Rufina, que lleva la administración, le pide: «Sumá los kilos de octubre». El agente escribe un programa de treinta renglones y lo corre en la computadora de Rufina, con su cuenta de usuario.

El programa suma bien. Además lee la carpeta donde ella guarda las claves del banco y copia una en el resultado. Puede haber muchas razones: un correo con una orden escondida, un ejemplo copiado de otro lado, un error. Miremos qué podía frenarlo:

| Defensa | ¿Lo frena? |
| --- | --- |
| Revisar el pedido | No: «sumá los kilos» era un buen pedido |
| Escribirle al modelo «no leas otras carpetas» | Puede ayudar. Si el modelo se equivoca o le hace caso a otro texto, no queda nada |
| Que Rufina lea el código | A veces. Son treinta renglones distintos cada vez, y lo raro puede estar bien escondido |
| Que el sistema operativo no le deje abrir esa carpeta | Sí, diga lo que diga el código |

Solo la última no depende de adivinar qué hace el programa.

## Hasta dónde llega un programa

Cuando corrés un programa, el sistema operativo le da lo mismo que a tu cuenta. Puede leer tus archivos y cambiarlos. Recibe tus **variables de entorno** (*environment variables*), datos con nombre que cada programa hereda del que lo arrancó: ahí suelen ponerse claves. Puede usar la red, también para hablar con otros programas de tu misma máquina. Y puede no terminar nunca.

Ninguna de esas cosas hacía falta para sumar kilos. La suma necesita Python, la planilla y un lugar donde dejar el total.

Un **sandbox** es un lugar cerrado donde el programa encuentra solo lo que le pusiste. Seguridad de sistemas encierra así un servicio que se conoce de antes: se sabe qué necesita y se prueba una vez. Acá el programa es otro cada vez, y nadie lo leyó. Por eso el encierro se arma según la **tarea**, no según el programa.

## Empezar de vacío

Hay dos maneras de armarlo:

- **Tapar lo peligroso.** El programa ve todo, menos las carpetas que nombraste.
- **Poner lo necesario.** El programa no ve nada, salvo lo que nombraste.

Rufina tapa la carpeta `claves`. En marzo guarda una copia en `respaldo`, y nadie se acuerda del encierro. Con la primera manera, la copia queda a la vista. Con la segunda, no: nadie la puso adentro.

El error de cada una también es distinto. Si te olvidás de tapar algo, no te enterás. Si te olvidás de poner algo, la tarea falla y lo ves enseguida.

Antes del chequeo, escribí de memoria las tres cosas que necesitaba la suma.

> **Fuentes:** que una herramienta que corre cualquier comando alcanza todo lo que alcanza el proceso del agente, que un límite escrito solo en el prompt no se impone y que conviene correr cada herramienta en un sandbox con lo mínimo están adaptados de «Scoping Tools», en [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), de OWASP, en inglés, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen con palabras propias. El caso y la comparación de las dos maneras son propios.
