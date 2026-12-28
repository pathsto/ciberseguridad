# Una regla por dato

Para comparar con tu frase: las etiquetas no son iguales porque lo que el modelo tuvo a la vista no fue lo mismo. En la tercera y la cuarta, el correo pudo elegir lo que escribió.

## Qué orígenes admite cada dato

La etiqueta sola no frena nada. Hace falta una regla que la mire **antes de actuar**. Se escribe para cada dato de cada herramienta, con una pregunta: si lo eligiera alguien de afuera, ¿qué es lo peor que pasa, y se puede deshacer?

| Dato | Si lo elige alguien de afuera | Admite |
| --- | --- | --- |
| Dirección del envío | Las cajas se van y no vuelven | solo base |
| Cantidad de cajas | Se vacía el depósito | persona |
| Día en que el comercio pasa a retirar | Se anota mal y se corrige con un llamado | persona, base o ajeno |

El día puede venir de un correo sin problema. Si todo lo ajeno estuviera prohibido, el agente no serviría para nada.

Dos cosas que se escriben mal seguido:

- **Tienen que estar admitidos todos los orígenes, no alguno.** «Ruta 3, km 41» es {base, ajeno}. Si alcanza con uno admitido, pasa.
- **Buscar también es usar un dato.** Si el correo dice «mandalo al comercio 22» y el programa busca esa ficha, la dirección sale de la base, y la eligió el correo. La herramienta que busca lleva su propia regla: qué comercio, solo de Julia.

La dirección tampoco admite *persona*. No es desconfiar de Julia: quizás la copió de un correo, y el programa no lo ve. Para cambiar una dirección se confirma con el comercio y se cambia la base. Es una decisión de esta fábrica; otro lugar podría admitirla y aceptar ese riesgo.

## Otro agente, con un MAC correcto

Un **MAC** (*message authentication code*) es un código corto que se calcula con el mensaje y una clave secreta. Si coincide, ese mensaje lo armó alguien que tiene la clave, y nadie sin ella lo cambió en el camino.

La fábrica tiene otro agente, que lee los correos y le pasa direcciones a este. Solo ellos dos tienen la clave. Llega «Ruta 9, km 41» con un MAC correcto. Sabés que la mandó el otro agente. **No sabés de dónde la sacó.** Como lee correos de cualquiera, la etiqueta es *ajeno*.

El MAC contesta quién lo mandó. El origen, quién lo eligió. Hacen falta los dos.

## Dos límites

1. **Un dato con buen origen puede estar equivocado.** Si ayer alguien cargó mal la dirección en la base, hoy sale con la etiqueta *base* y la regla la deja pasar.
2. **Que el dato sea correcto no dice que haya que actuar.** La dirección es la buena, y quizás esas cajas ya se mandaron el lunes.

Hay más: alguien tiene que escribir las reglas y mantenerlas. Y esta versión chica sigue los valores que se copian, se pegan o se escriben, no las decisiones: si el programa hace algo distinto según lo que dice un correo, ninguna etiqueta lo muestra. Los autores del artículo también dicen que el suyo no resuelve del todo el problema.

## Para decidir

La fábrica quiere sumar una herramienta que manda un aviso: `avisar(comercio, texto)`. Antes del chequeo, escribí qué orígenes admitirías para cada uno de los dos datos y qué es lo peor que puede pasar con tu regla.

## Para llevarte

- Con los pasos fijos, un texto ajeno todavía puede elegir los datos.
- La etiqueta la pone el programa en la puerta y viaja con el valor. Al combinar, los orígenes se unen.
- Lo que escribe un modelo lleva los orígenes de todo lo que leyó.
- La regla pide que todos los orígenes estén admitidos. Buen origen no quiere decir dato correcto ni acción debida.

> **Fuentes:** mirar la etiqueta de cada valor al usar una herramienta está adaptado de los §§2 y 5.3, y que haya que escribir y mantener las reglas y que el problema no quede resuelto, del §9.3, de [Defeating Prompt Injections by Design](https://arxiv.org/abs/2503.18813), de Edoardo Debenedetti y colegas, en inglés, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: resumen con palabras propias. Para qué sirve un MAC está en la introducción de [RFC 2104](https://www.rfc-editor.org/rfc/rfc2104.html), de H. Krawczyk, M. Bellare y R. Canetti, en inglés, sin licencia abierta: solo enlace y paráfrasis. El caso y la tabla de reglas son propios.
