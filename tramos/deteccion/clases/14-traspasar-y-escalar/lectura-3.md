# Una nota que se pueda seguir (9 min)

Termina tu turno y el caso sigue abierto. Mañana lo toma otra persona. Tus apuntes tienen todo, en el orden en que pasó, con lo que creíste a las tres y desmentiste a las cinco. A vos te sirven. Quien llega tendría que rehacer tu tarde para entenderlos.

Una **nota de traspaso** (*handover note*) dice cómo está el caso **ahora**. Tiene siete partes:

| Parte | Qué contesta | Cómo se nota que falta algo |
| --- | --- | --- |
| **Se sabe** | Los hechos, cada uno con la línea del registro que lo muestra | Dice «se confirmó» y no dice dónde |
| **No se sabe** | Lo que falta averiguar y por qué: qué registro no alcanza | Está vacía |
| **Se hizo** | Cada acción, a qué hora y cómo se deshace | «Se tomaron medidas» |
| **No tocar** | Qué se rompe o se pierde si alguien lo hace, y hasta cuándo | No está, y alguien reinicia el equipo |
| **Próximo paso** | Una sola acción, quién la hace y a qué hora | «Seguir investigando» |
| **Responsable** | Una persona, con nombre | «El equipo» |
| **Revisión** | Cuándo se vuelve a mirar, aunque no haya novedades | «Pronto» |

## Tres cuidados

**Lo que creés va en «no se sabe».** Si el agente leyó un texto y medio minuto después cambió de carpeta, eso son dos hechos. Que el texto lo haya causado es una sospecha. Escrita como un hecho, mañana nadie la va a revisar.

**Una búsqueda vacía necesita su aclaración.** En este tramo, cada fuente de cada equipo manda una **señal** por hora, aunque no pase nada. Si faltan señales, «no encontré nada» quiere decir «no hay datos de esas horas». Va en «no se sabe», con las horas que faltan.

**La hora de revisión sale del caso.** Si algo se borra solo a las 18:00, revisar a las 18:30 no sirve. Buscá el primer plazo que vence y poné la revisión antes, con tiempo para hacer algo.

## Media nota

**Caso ficticio.** En una imprenta de mapas, a las 19:00, alguien deja esto:

```text
[se sabe]
- La cuenta «prensa» borró 14 planos entre las 16:02 y las 16:05: archivos.log:88 a archivos.log:101.
- Los borrados salieron de la computadora del depósito: archivos.log:88.

[no se sabe]
- Quién usaba «prensa»: es una cuenta que comparten cuatro personas.

[se hizo]
- 16:40: suspendí «prensa» (cuentas.log:12). Se deshace al activarla. Mientras tanto, el depósito no imprime.

[no tocar]
- No vaciar la papelera del servidor: los 14 planos están ahí. Se vacía sola cada noche a las 23:00.
```

Faltan tres partes. Escribilas en tu hoja antes de seguir: próximo paso, responsable y revisión. Fijate qué hora manda. Vas a encontrar una pregunta sobre esto en el chequeo.

## El traspaso termina cuando te contestan

Mandar la nota no es haber traspasado el caso. Puede no haberse leído. Hasta que la otra persona dice «lo tengo», el caso **sigue siendo tuyo**.

El capítulo que vas a leer lo pide así para quien dirige un incidente: decir de forma explícita que la otra persona queda a cargo y no cortar la llamada hasta que lo confirme. También pide avisar al resto quién sigue.

## La prueba

Una nota se prueba como una regla: buscando dónde falla. Cerrá los registros y tus apuntes. Con la nota y las líneas que cita, contestá lo que preguntaría quien llega: qué pasó, qué está frenado, qué no puede tocar, qué hace primero.

Lo que contestás de memoria **faltaba en la nota**. Es difícil notarlo el mismo día, porque todavía te acordás. Si podés, repetila al otro día.

## Para llevarte

- Los criterios se escriben antes del caso, alcanza con que se cumpla uno y dicen a quién se llama.
- Si sigue pasando, está en tu lista y se puede deshacer, primero lo frenás.
- La nota separa lo que se sabe, con su línea, de lo que se cree.
- El caso es tuyo hasta que otra persona confirma que lo tiene.

> **Solo enlace:** el traspaso explícito, que termina con una confirmación y se le avisa al resto, de «Clear, Live Handoff», en [Managing Incidents](https://sre.google/sre-book/managing-incidents/), de Andrew Stribblehill, CC BY-NC-ND 4.0. Paráfrasis.
>
> **Fuente:** registrar lo que se encuentra y lo que se hace durante una investigación, de RS.AN-06 en la [SP 800-61r3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf) del NIST, dominio público en Estados Unidos. Cambios: paráfrasis; las siete partes, la prueba y la imprenta son propias.
