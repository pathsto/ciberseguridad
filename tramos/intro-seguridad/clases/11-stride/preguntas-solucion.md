# Referencia: de las preguntas a las filas

**Caso ficticio: La Hornalla.**

| Pregunta | Lugar y categoría | Qué podría pasar | Fila | Qué constancia la cerraría |
|---|---|---|---|---|
| Q1 | D1, Information disclosure | Alguien ajeno lee una copia | 14 | Una lista de dónde está cada copia y qué cuentas pueden abrirla, con fecha |
| Q2 | D3, Tampering | Alguien sin permiso crea o cambia una cuenta | 19 (nueva) | Qué programa las crea, quién puede usarlo y una prueba con una cuenta sin ese permiso |
| Q3 | E2, Spoofing | Alguien que no es la empresa avisa un pago | 1 | La parte del diseño que dice cómo se comprueba y una prueba con un aviso falso, hecha en un entorno propio |
| Q4 | F2, Information disclosure | Alguien ve el estado de un pedido ajeno | 4 | Qué dato pide la página y una prueba con dos pedidos de prueba |
| Q5 | F12, Information disclosure | El mensaje sale hacia un número que no es el del cadete | 17 | Dónde está guardado ese número y quién puede cambiarlo |

**La que faltaba es Q2.** D3 no estaba en el recorte. Su fila completa:

| N.º | Lugar | Categoría | Qué podría pasar | ¿Consta un control? | Qué falta preguntar |
|---|---|---|---|---|---|
| 19 | D3 | Tampering | Alguien sin permiso crea o cambia una cuenta | No consta. C8 dice quién lee las cuentas, no quién las escribe | ¿Quién crea y cambia las cuentas, y con qué programa? (Q2) |

**Otras respuestas que valen.**

- **Q1** también toca la fila 15: si nadie sabe dónde están las copias, tampoco consta que sirvan para recuperar la lista.
- **Q2** como Elevation of privilege, si tu frase dice que alguien termina haciendo lo que su cuenta no permitía. El lugar es entonces el programa que lo deja.
- **Q5** como Tampering, si tu frase dice que alguien cambia el número guardado. El lugar es donde esté guardado, y hoy no se sabe: anotalo así.

## Preguntas nuevas

Hay ocho filas en «No consta» que no salen de Q1 a Q5: 3, 5, 7, 8, 11, 12, 16 y 18. Por ejemplo:

- Fila 3: ¿queda anotado qué cuenta cambió cada precio, y cuándo?
- Fila 18: ¿cómo se entera la cocina de que un mensaje no llegó?

En la clase 10 buscaste datos sin origen. STRIDE agregó otras preguntas porque también mira lo que se niega, lo que se cae y lo que se imita.

## Un alcance posible

«Se revisaron P2, D1, F12 y siete casillas sueltas. El resto de las 91 preguntas no se miró. La lista muestra qué podría pasar y qué consta según C1 a C13. No demuestra que algo haya pasado, que falte un control ni que no existan otras amenazas.»

Si escribiste «la app es segura salvo por estas filas», afirmaste algo sobre lo que no miraste.
