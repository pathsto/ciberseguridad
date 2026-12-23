# ¿Alcanza con palabras fijas?

## Primero, qué sería correcto

Antes de escribir una regla, escribí qué tendría que pasar con cada pedido. Si lo hacés después, es fácil mirar lo que contestó el programa y pensar «sí, algo así». Escrito antes, el resultado no se acomoda.

Con el resultado al lado, cada respuesta cae en uno de tres casos:

- **Bien:** hizo lo que tenía que hacer.
- **Nada:** no encontró una regla y lo dejó para otro.
- **Mal:** hizo algo que no iba.

Los dos últimos no se suman. «Nada» deja un pedido esperando, y se ve. «Mal» pide una tarea que nadie necesita, y puede pasar por resuelto. Un programa que contesta menos y no se equivoca puede servir más que otro que contesta todo.

## Un caso resuelto

Caso ficticio. Un taller restaura acordeones. Quiere separar los mensajes que piden **presupuesto**, y alguien escribe: «si dice *presupuesto*, mandar el formulario».

Llegaron estos cuatro mensajes, y los cuatro lo piden:

1. «Quisiera un presupuesto para un acordeón de 80 bajos.»
2. «Presupuesto, por favor. Le fallan tres teclas.»
3. «¿Me pasan un presupuesto para afinarlo?»
4. «Hola, necesito presupuesto antes del viernes.»

La palabra está en los cuatro. Es una buena candidata. Falta la otra mitad de la prueba: ¿aparece en mensajes que piden **otra cosa**?

5. «Acepto el presupuesto. ¿Cuándo empiezan?»

Con esa regla, a quien ya aceptó le llega otra vez el formulario. Es un «mal». Se arregla mirando antes la palabra «acepto». **El orden de las reglas importa:** el programa devuelve la primera que se cumple.

Una regla alcanza si pasa las dos pruebas:

- la palabra o el dato está en **todas** las formas en que llega ese pedido;
- no dispara en pedidos que necesitan **otro** resultado.

## Uno para completar

El mismo taller quiere reconocer los mensajes sobre un **fuelle roto**, la parte que se abre y se cierra. Llegaron así:

1. «Pierde aire por el costado.»
2. «Se escucha un soplido cuando lo abro.»
3. «Hay un tajo en la parte que se estira.»
4. «Se desinfla solo.»

Completá, en tus notas: «La palabra que se repite en las cuatro es…. Si escribo una regla para cada una, el quinto mensaje…. Para entender de qué hablan, además de leerlos hace falta….»

Siempre se puede agregar una palabra más. La pregunta es si la regla va a servir para el mensaje que **todavía no llegó**. Por eso se prueba con formas que no miraste al escribirla. Un programa puede tener guardados los textos que ya vio, contestar bien todos y no reconocer el siguiente.

> **Fuente:** que clasificar se puede hacer con un modelo o con un método más tradicional, mientras se haga bien, y que hay que medir antes de sumar complejidad, de [Building effective agents](https://www.anthropic.com/research/building-effective-agents), de Anthropic, en inglés, que solo se enlaza. Cambios: resumen con palabras propias. Los tres casos, las dos pruebas y los ejemplos son propios.
