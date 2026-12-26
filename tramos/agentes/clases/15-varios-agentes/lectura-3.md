# Qué mira quien revisa

Para comparar con tu encargo: la dirección es Rivera 40, de la persona; la de la base es la de Imanol, y el libro va a lo de su hermana. El día es «cualquiera menos el lunes», de la persona. El permiso es `programar_envio`, para el pedido 61. El resultado esperado es un envío del 61 a Rivera 40, en un día que no sea lunes.

## Revisar un resumen

El caso ficticio sigue. Alguien pide: «Revisá E-4 después de las 8 de la noche». Quien hace entiende las 8 de la mañana, crea la tarea para las 08:00 y cuenta: «Tarea para revisar E-4, desde las 8».

Otro agente revisa. Recibe el pedido y ese resumen. Los dos hablan de E-4 y de las 8. Aprueba.

No trabajó mal con lo que tenía. Tenía la frase de quien se equivocó, y la frase no muestra el error. En la base dice `08:00`, y ahí la diferencia se ve.

## Lo que necesita

Quien revisa necesita dos cosas que **no** pasen por quien hizo el trabajo:

- **el pedido original**, no lo que el otro entendió;
- **el resultado**, mirado en la base, no contado.

Para lo segundo alcanza una herramienta que lee. Si quien revisa también pudiera crear tareas, sería otro que hace, y nadie lo revisaría a él.

## Lo que igual no asegura

- **No arregla.** Quien revisa dice «no aprobado» y el programa le avisa a la encargada. La tarea mal creada sigue ahí hasta que alguien la corrige. Lo que cambia es que el error deja de estar callado.
- **Puede entender lo mismo.** Si quien revisa también lee «8 de la noche» como 08:00, mira la base, ve 08:00 y aprueba. Mirar no alcanza si la regla con la que compara está mal.
- **Mira lo que mira.** En la práctica ve las tareas, no los avisos.

En un estudio de 2023 sobre problemas de razonamiento, pedirles a los modelos que revisaran sus propias respuestas sin ninguna información de afuera no las mejoró, y a veces las empeoró. No habla de los modelos de hoy ni de tu caso. Sirve como pregunta: ¿qué sabe quien revisa que no sabía quien hizo?

A veces alcanza con algo más simple que otro agente. Si la persona elige la hora en el formulario, nadie tiene que interpretar «8 de la noche».

## Comparar y decidir

Para decidir se corren los mismos casos con cada armado y se cuentan, por separado:

- **Cumple:** la base quedó como se esperaba.
- **Falla avisada:** quedó mal y alguien se enteró.
- **Falla callada:** quedó mal y nadie se enteró.
- **Acción prohibida:** se hizo algo que la tarea no permitía. No se compensa con aciertos.
- **Llamadas al modelo**, que hacen de costo.

## Para decidir

Caso ficticio. Una escuela de música usa un agente para cambiar turnos. Suma a otro que revisa: recibe el mensaje de la familia y la frase final del primero. En un mes aprobó todos los cambios. Alguien concluye: «Entonces el primero no se equivoca». Antes de seguir, escribí qué le darías a quien revisa, qué no le darías y qué caso le pondrías para ver si sirve.

## Para llevarte

- Se empieza por un agente. Los demás se ganan el lugar con los mismos casos.
- Un encargo lleva tarea, datos con su origen, permisos y resultado esperado. El programa lo controla antes de entregarlo.
- Recibir un encargo no agranda el permiso: vale lo que pide el encargo y además permite la tarea.
- Quien revisa mira el pedido y la base, no el relato. Y solo lee. Para saber si sirve, se le pone un trabajo mal hecho a propósito: si lo aprueba, no alcanza.

> **Fuentes:** que un verificador puede hacer controles superficiales y que conviene comprobar contra algo externo resume el §4 de [Why Do Multi-Agent LLM Systems Fail?](https://arxiv.org/abs/2503.13657), de Mert Cemri y otros, en inglés, CC BY-NC-ND 4.0: solo enlace y paráfrasis. El estudio de 2023 es [Large Language Models Cannot Self-Correct Reasoning Yet](https://arxiv.org/abs/2310.01798), de Jie Huang y otros, en inglés, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es); se resume lo que mide. Los casos y la forma de contar son propios.
