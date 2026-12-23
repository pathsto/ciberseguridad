# De una amenaza a una frase que se pueda probar

## Dos ideas para recordar

Un **límite de confianza** (*trust boundary*) es el lugar donde cambia quién controla algo o quién puede usarlo. Ahí conviene preguntar qué se comprueba, porque lo que llega del otro lado lo decidió otra persona.

**STRIDE** es una lista de seis preguntas para no olvidar formas de salir mal: ¿alguien se hace pasar por otro?, ¿cambia un dato?, ¿niega lo que hizo?, ¿ve lo que no le toca?, ¿deja a otros sin servicio?, ¿hace más de lo que su permiso incluye? Sus nombres son *Spoofing*, *Tampering*, *Repudiation*, *Information disclosure*, *Denial of service* y *Elevation of privilege*.

Con eso sale una lista de amenazas. Esta clase va un paso más allá: qué escribir para que mañana alguien pueda comprobar que cada amenaza está frenada.

## Un caso resuelto

**Caso ficticio.** Un coro tiene un sitio. Quien canta entra y baja partituras. Quien archiva las sube y las borra. Quien dirige ve además el teléfono de cada persona. En el modelo de amenazas hay una fila:

> *Information disclosure*: alguien que canta podría ver el teléfono de otra persona del coro.

Dice qué puede salir mal. No dice cómo tiene que comportarse el sitio. Para eso se escribe un **requisito**, con cuatro partes:

> **[quién]** no puede **[acción]** sobre **[dato]**, y se nota porque **[resultado]**

1. **Quién.** Un rol, no «un atacante». Acá, quien canta. Con el rol ya sabés con qué cuenta hacer la prueba.
2. **Acción.** Un verbo: ver, cambiar, borrar, negar. Acá, ver.
3. **Dato.** Cuál, y de quién. Acá, el teléfono de otra persona.
4. **Resultado.** Lo que aparece cuando alguien lo intenta: la respuesta, el dato que quedó igual o el renglón del registro.

Queda así:

> Quien canta no puede ver el teléfono de otra persona, y se nota porque la página de esa persona no trae el teléfono y la lista del coro tampoco.

Quien no estuvo en la conversación puede entrar con una cuenta de quien canta, abrir las dos páginas y contestar sí o no.

## Frases que no se pueden probar

| Frase | Qué le falta |
| --- | --- |
| «El sitio tiene que ser seguro» | Todo: quién, qué y sobre qué |
| «Nadie puede hackear las partituras» | La acción. ¿Verlas, cambiarlas, borrarlas? |
| «Los teléfonos se guardan cifrados» | Es una medida. No dice quién puede verlos cuando el sitio los muestra |
| «Quien canta no puede ver teléfonos, y se nota porque el sitio anda bien» | Un resultado que cambie si la regla falta |

La última es la más engañosa, porque tiene la forma correcta. Para revisar un resultado, preguntate: **si la regla no estuviera, ¿vería otra cosa?** El sitio andaría igual de bien mostrando los teléfonos. Ese resultado no distingue nada.

Un detalle más. Un sitio que rechaza todo cumple cualquier lista de «no puede». Por eso, al lado de cada requisito, anotá quién **sí** puede. Acá, quien dirige ve los teléfonos.

## Para completar

Otra fila del coro, de *Repudiation*: quien archiva podría borrar una partitura y decir que no fue. Terminala en tu hoja:

> Quien archiva no puede negar que borró una partitura, y se nota porque…

> **Fuente:** las seis categorías y que cada amenaza lleva una respuesta que se vuelve un requisito, adaptado de [Threat Modeling Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html), secciones «Threat Identification» y «Response and Mitigations», de OWASP Cheat Sheet Series. El límite de confianza, de [Threat Modeling Process](https://community.owasp.org/Threat_Modeling_Process), sección «Data Flow Diagrams», de OWASP. Las dos, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen con palabras propias. La forma del requisito, las preguntas y el caso son propios.
