# Cuándo el paso siguiente depende de lo que aparezca

Para comparar con tus notas de la lectura 2: no se repite ninguna palabra que sirva; el quinto mensaje puede venir con otra, y para entenderlos no hace falta nada más que leerlos. Es para una llamada al modelo.

## Muchos pasos no son un agente

Caso ficticio. En una hemeroteca, cada diario que llega pasa por cinco pasos: buscar el título, copiar la fecha, elegir el estante, imprimir la etiqueta y anotarlo. Son varios pasos y usan herramientas. Pero son **siempre los mismos**, en el mismo orden. Eso es un programa con cinco líneas.

Tampoco hace falta un agente porque haya un «si». «Si el estante está lleno, usar el de al lado» es una regla. Mientras alguien pueda escribir los caminos, conviene escribirlos: se pueden leer y probar uno por uno.

Un agente empieza a tener sentido cuando no se pueden escribir. Se lee algo, y recién ahí se sabe qué mirar después.

## ¿Y si le damos el dato antes?

Hay un punto medio. El programa busca la ficha, la agrega al prompt y hace **una sola** llamada. Es una buena idea, y muchas veces alcanza. Sirve cuando se sabe **de antemano** qué buscar.

Deja de alcanzar cuando la ficha dice que hay que buscar otra, y no se podía saber cuál antes de leerla.

Para distinguirlo, seguí el recorrido a mano con varios pedidos parecidos y anotá los pasos:

- si salen iguales, escribí el programa;
- si con una búsqueda conocida alcanza, agregala y hacé una llamada;
- si cada uno va por otro lado, es para un agente.

## Lo que ninguna opción automática arregla

**Un dato que nadie del sistema tiene.** Un socio pregunta si puede sacar diarios de la sala. No hay una norma y nadie lo decidió. Un modelo puede contestar igual, y bien escrito: «sí, hasta tres por semana». No lo leyó en ningún lado. Un agente puede buscar mejor, y tampoco lo va a encontrar. Lo que falta es que alguien decida.

**Un error que no se deshace.** Una nota en una ficha se corrige. Un mensaje a todos los socios ya salió. Lo que cuenta no es si el programa acierta casi siempre: es qué pasa la vez que no. El programa puede dejar un **borrador**, y una persona lo manda.

## Para decidir sin ayuda

Caso ficticio. Una sala de ensayo quiere «un agente para todo». Estos son tres de sus trabajos:

- Cada lunes, sumar las horas de cada grupo y dejar el total en su ficha.
- Leer lo que escribe cada grupo al irse y marcar si se queja del sonido, de la limpieza o de otra cosa.
- Cuando un grupo no paga, cambiar la cerradura de su armario y vender lo que hay adentro.

Antes del chequeo, escribí quién resolvería cada uno y qué dato te haría cambiar de idea.

## Para llevarte

- Escribí primero el resultado correcto. Después elegí con qué lograrlo.
- Reglas, si alcanzan las palabras o los datos fijos. Una llamada, si alcanza con interpretar. Un agente, si lo que devuelve una herramienta decide el paso siguiente.
- Si falta un dato que nadie tiene, o si equivocarse no se puede deshacer, es para una persona.
- Contá lo que salió mal aparte de lo que quedó sin contestar, y probá con formas que no miraste al escribir.

> **Fuente:** la diferencia entre un recorrido fijo escrito en código y un agente que dirige sus pasos, que a menudo alcanza con una sola llamada a la que se le agregan datos, y que un agente sirve cuando no se puede escribir un camino fijo, de [Building effective agents](https://www.anthropic.com/research/building-effective-agents), de Anthropic, en inglés, que solo se enlaza. Los problemas abiertos y los procesos de varios pasos como situaciones para un agente, de la lección 1 de [Agentes de IA para principiantes](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/es/01-intro-to-ai-agents/README.md), de Microsoft, [licencia MIT](https://github.com/microsoft/ai-agents-for-beginners/blob/main/LICENSE). Cambios: resumen con palabras propias. Los casos son propios.
