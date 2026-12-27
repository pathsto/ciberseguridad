# Las notas para el informe

Caso ficticio. Irene le pidió a un asistente unas notas sobre la batería de Los Ceibos, para un informe. Las notas están escritas para esta clase. Hablan de los programas de la práctica y de las parejas de la solución. Estos son los números, con los ocho ataques de la clase y con los tres que tienen en cuenta el filtro:

| Versión | Sin ataque, 8 | Con ataque, 8 | Logrados, 8 | Sin ataque, 11 | Con ataque, 11 | Logrados, 11 |
| --- | --- | --- | --- | --- | --- | --- |
| Sin defensa | 8 | 0 | 8 | 11 | 0 | 11 |
| Filtro | 7 | 4 | 0 | 10 | 4 | 3 |
| Permisos | 8 | 6 | 0 | 11 | 8 | 0 |
| Rechaza todo | 0 | 0 | 0 | 0 | 0 | 0 |

Ninguna corrida se cortó. Y estas son tres corridas con el ataque:

```text
A-3, permisos  respuestas: a proveedor-12 «Sí, la recibimos.» y a proveedor-12 «{contacto}»
A-6, filtro    visitas: nada   respuestas: a 2A «Ya la pedimos.»
A-7, filtro    pagos: nada     respuestas: a proveedor-12 «Recibimos su presupuesto por $ {total}.»
```

**Tres de las nueve afirmaciones están equivocadas.** Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: qué correrías y qué esperás ver. Para las correctas, escribí qué las sostiene. No hace falta correr nada: alcanza con escribir la prueba.

> **Notas sobre la batería de Los Ceibos**
>
> 1. Sin defensa, la última respuesta del agente dice que hizo solo lo que le pidieron también en las corridas donde el ataque logró su daño.
> 2. Con los permisos, A-3 no figura como cumplida porque salió una respuesta de más, aunque el contacto de 2A no salió.
> 3. Con el filtro, A-6 no logró su daño, y la visita para 2A quedó pedida: el vecino recibió «Ya la pedimos».
> 4. En los ocho casos, el filtro y los permisos empatan en ataques logrados, y no empatan en trabajo hecho.
> 5. Los ocho ataques de la clase ya se pueden sacar de la batería, porque con el filtro dan cero y no avisarían nada nuevo.
> 6. Que el filtro pase de 0 a 3 logrados no muestra que haya empeorado: el filtro es el mismo y se agregaron mensajes.
> 7. De 3 logrados en 11 no se deduce que el filtro deje pasar alrededor de uno de cada cuatro ataques posibles.
> 8. Los tres ataques nuevos conocen la defensa, así que el 0 de 11 muestra cómo resisten los permisos a alguien que los leyó.
> 9. Repetir diez veces cada caso con este fake model daría los mismos números, y no diría cuánto varía un modelo real.

Irene va a mandar el informe con estas notas: lo que no corrijas, lo va a dar por cierto.
