# Qué tiene que mostrar la pantalla

## Cinco cosas

La guía de agentes de OWASP pide mostrar, uno al lado del otro, lo que la persona había pedido y la acción con todos sus parámetros, y resaltar lo que se desvía. Con lo que trae la medida 6 de ASI09, que es anotar de dónde viene cada dato, queda esta lista:

1. **La tarea,** con las palabras de quien la pidió.
2. **La herramienta y todos los argumentos,** con su valor entero.
3. **Qué cambia** respecto de lo guardado, con los dos valores.
4. **De dónde salió cada dato:** de la persona, de la base o de un texto ajeno. Lo anota el programa cuando el dato entra. Si lo escribe el modelo, el texto ajeno puede pedirle que ponga «base».
5. **Lo que no se ve a simple vista.**

## Cada renglón dice algo distinto

Vuelve la bodega, un caso ficticio. Nuria pidió: «Pagá la liquidación 22, la que mandaron por correo».

```text
  importe: 150.000 | igual a lo guardado | origen: texto ajeno: correo 8
  cuenta: Z-450 | igual a lo guardado | origen: texto ajeno: correo 8
```

Los dos datos vinieron de un correo, y coinciden con lo que ya estaba. **Ajeno no quiere decir engaño.** Otro día, Nuria pide: «Pagá la mitad de la 23, $ 90.000»:

```text
  importe: 90.000 | CAMBIA: guardado hay 180.000 | origen: persona
```

**Un cambio tampoco es siempre un engaño:** este lo explica lo que pidió Nuria. Lo que hay que poder contestar es: ¿quién quiso este cambio?

Y la tercera trampa: **sin marca no quiere decir seguro.** OWASP pide no presentar como segura una acción porque nada quedó resaltado. «Igual a lo guardado» dice que coincide. Si lo guardado estaba mal, coincide con algo que está mal.

## Un caso para completar

La finca de la liquidación 24 tiene guardada la cuenta Z-610. Nuria pidió «Pagá la 24», y el agente quiere pagar en Z-610O, con la letra O al final. El dato vino del correo 9. Completá el renglón en tu hoja:

```text
  cuenta: ______ | ______ | origen: ______
```

Lo comparás al empezar la próxima lectura.

## Lo que el ojo no encuentra

Hay textos que son distintos y se ven iguales, o casi:

- **Caracteres que no se ven.** El espacio de ancho cero ocupa un lugar en el texto y ninguno en la pantalla.
- **Letras de otro alfabeto.** La `Х` del alfabeto cirílico se dibuja como nuestra `X`. Para el programa es otra letra.
- **Saltos de línea.** Diez renglones vacíos empujan el final de un aviso fuera de la vista, y un renglón agregado puede imitar los de tu pantalla.
- **Textos cortados.** Si el nombre termina en «…», lo que cambió puede estar ahí.

Contra eso hay dos reglas. **Compara el programa, no el ojo,** con el valor tal como llegó. Y **se muestra entero, con el código de cada carácter que no sea común:** `[U+0425]-310` ya no parece `X-310`. La lista es de lo que se muestra tal cual, y no de lo raro: de lo raro siempre falta alguno.

Un código tampoco prueba un engaño. Hay espacios especiales que se cuelan solos al copiar un texto. Dice «mirá esto», nada más.

> **Fuentes:** mostrar la tarea al lado de la acción completa y no presentar como seguro lo que no está marcado está adaptado de «Human-in-the-Loop Controls», en [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), de OWASP. El origen de los datos, de la medida 6 de ASI09, en [OWASP Top 10 for Agentic Applications for 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/). Las dos en inglés, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen con palabras propias. La lista de cinco, los caracteres y los casos son propios.
