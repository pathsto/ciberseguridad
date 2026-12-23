# Una regla que acierta puede llenar la cola (8 min)

Un sistema de detección de intrusiones (*intrusion detection system*, IDS) es un programa que mira el tráfico, lo compara con reglas y **avisa** cuando algo coincide. Alguien tiene que leer esos avisos. Si casi ninguno sirve, se dejan de leer, y con ellos también los que servían.

Lo primero que sorprende es de dónde sale el ruido. No hace falta que la regla sea mala.

## Un caso resuelto

**Caso ficticio.** Por la red de un taller que fabrica trineos pasan 10.000 conexiones en un día. De esas, 10 son un problema. Una regla detecta 9 de esas 10 y, además, avisa en el 1 % de las otras.

1. **Los problemas.** Avisa en 9 y se le escapa 1.
2. **Lo demás.** Son 10.000 − 10 = 9.990 conexiones. El 1 % da 99,9.
3. **La cola.** 9 + 99,9 da unas 109 alertas.
4. **Lo que sirve.** 9 de 109, más o menos una de cada doce.

| | Conexiones | Con aviso | Sin aviso |
| --- | --- | --- | --- |
| Son un problema | 10 | 9 | 1 |
| No lo son | 9.990 | unas 100 | unas 9.890 |

La regla se equivoca poco: una vez de cada cien. Pero tiene 9.990 oportunidades de equivocarse y solo 10 de acertar. **Qué parte de la cola sirve depende de la regla y también de cuántos problemas hay.** Por eso una regla que anda bien en un lugar puede ser puro ruido en otro.

## Tres números, no uno

Para comparar una regla antes y después de tocarla hacen falta tres cuentas:

- **avisos útiles:** los que hablan de un problema;
- **avisos inútiles:** los demás;
- **casos perdidos:** problemas que quedaron **sin ningún aviso**.

El tercero cuenta problemas, no avisos. Si un mismo problema dio tres avisos y quedan dos, no se perdió ningún caso. Si dio uno y se calló, sí.

Ese número no sale de la cola: lo que no avisó no está ahí. Sale de otra fuente, como el registro del servidor o alguien que lo cuenta. Por eso siempre es «perdidos **que conocemos**».

## Dos maneras de no servir

El taller tiene una regla llamada «Alguien abrió la consola de la caldera». Avisa ante cualquier conexión al puerto 8080 de un servidor. Mirá dos avisos inútiles:

- **La regla se equivocó.** Alguien miró el menú del comedor, que también atiende en el 8080, en otro servidor. El aviso dice que abrieron la consola y nadie la abrió.
- **La regla acertó sobre algo permitido.** La encargada de la caldera abrió la consola, como todos los lunes. Pasó justo lo que dice el aviso, y tenía permiso.

Se nota con dos preguntas, en este orden: ¿pasó lo que dice el aviso? Si pasó, ¿estaba permitido?

Separarlos importa porque se arreglan distinto. En el primero hay que cambiar lo que busca la regla. En el segundo, la regla está bien, y corregirla la haría peor: lo que falta es anotar un permiso.

Mucha gente llama «falso positivo» a los dos. La guía del NIST lo define como tomar por malicioso algo que no lo es, y ahí entran ambos. En un estudio de 2022 con analistas de seguridad aparece la diferencia: una *false alarm* avisa sin que haya pasado nada de seguridad; un *benign trigger* es una alarma verdadera sobre algo que la organización acepta por un motivo de trabajo.

> **Solo consulta:** [NIST SP 800-94](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-94.pdf), final del §2.2, y [99% False Positives](https://www.usenix.org/system/files/sec22-alahmadi.pdf), de Bushra Alahmadi, Louise Axon e Ivan Martinovic, §6, los dos en inglés. Paráfrasis; el taller y los números son propios.
