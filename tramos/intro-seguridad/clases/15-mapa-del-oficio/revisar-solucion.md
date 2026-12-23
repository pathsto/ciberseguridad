# Referencia: siete observaciones

**Caso ficticio: El Banco Largo.** Tus palabras pueden ser otras. Cada observación tiene que decir dónde, qué, por qué y qué pide.

## Lo que no puede esperar

**1. Punto 5, informe.** *Qué vi:* hay un préstamo copiado de la lista, con el dato de una persona. *Por qué importa:* el proyecto se publica, y para entender la lista alcanza con los nombres de las columnas. *Hay que corregir:* sacarlo antes de seguir y poner «nombre, teléfono, herramienta, fecha».

Fijate que la observación no repite el nombre ni el teléfono. Cuenta entre las tres de la Revisión 2.

## Revisión 1

**2. Diagrama.** *Qué vi:* falta la empresa de mensajes y el flujo que le lleva teléfono y herramienta. *Por qué importa:* B5. Los teléfonos salen de El Banco Largo y nadie se preguntó quién los ve ahí. *Hay que corregir:* agregar la entidad E3, el flujo de P2 a E3 y el límite que cruza. Después, preguntar qué puede salir mal ahí.

**3. Fila 2.** *Qué vi:* dice «No consta». *Por qué importa:* B6. Se probó con una cuenta de voluntario y no dejó. *Hay que corregir:* pasarla a «En parte» (B6). Queda afuera quien use la cuenta de la coordinadora.

**4. Fila 3.** *Qué vi:* habla del nombre y el teléfono en la página. *Por qué importa:* B4 y el propio F2 dicen que la página no los muestra. *Hay que corregir:* sacarla y anotar B4. Si se deja, alguien va a gastar tiempo en ocultar algo que no está.

**5. Fila 4.** *Qué vi:* dice «Sí» y que no falta preguntar nada. *Por qué importa:* B7. Nadie recuperó un préstamo desde el backup, así que no se sabe si sirve. *Hay que corregir:* pasarla a «En parte» y preguntar cuánto tarda recuperar uno de prueba.

## Revisión 2

**6. Hoja 2.2.** *Qué vi:* está «Cortada» porque nunca hubo un problema. *Por qué importa:* que no haya pasado no muestra qué lo impide. Sin una prueba, es «No consta», y la rama 2 también. *Hay que corregir:* cambiar los dos estados y preguntar si el disco pide contraseña.

**7. Control C2.** *Qué vi:* se comprueba con «ya se dijo en la reunión». *Por qué importa:* es un pedido. Haberlo dicho no muestra que se cumpla. *Hay que corregir:* sacarlo de los controles o anotarlo como pedido. C1 y C3 sí se pueden comprobar.

## Una cosa que está bien

Por ejemplo: C3 dice qué intentar y qué tiene que pasar, y responde a la fila 7. O: el alcance avisa que no se relevó dónde se guardan las cuentas.

## Qué cambia en «lo primero»

La razón se cae: la rama 1 ya no es la única sin cortar, porque la 2 tampoco lo está. La raíz sigue en «No consta». C1 puede seguir primero, pero con otra razón: 1.2 consta como posible, y con la llave puesta y probada ya no alcanzaría con la contraseña. C3 hace falta igual: quien se fue puede conservar su cuenta y su llave. Averiguar si el disco pide contraseña es una pregunta corta y conviene hacerla antes de decidir.

## Otras respuestas

| Si anotaste | Mirá esto |
|---|---|
| Pusiste la fila 4 en «No consta», o «todavía no cuenta» | También vale, con B7 al lado: consta que se copia, no que sirva (clase 14). Lo que no vale es el «Sí» |
| «Falta el límite con el disco del local» | Es una **Sugerencia** válida: depende de quién entra al local, y no consta |
| «La fila 7 tendría que ser Spoofing» | Usa su propia cuenta y hace más de lo que le corresponde: es Elevation of privilege |
| «La fila 1 está mal: hay contraseña (B3)» | La contraseña es lo que se está usando. No frena a quien la tiene |
| «El alcance está incompleto: no dice dónde están las cuentas» | Lo dice. Avisar qué no se miró es lo que se espera |
| «Faltan amenazas» | Seguro que sí, en todo modelo. Proponé una, con su lugar, en una nota aparte |
| Encontraste la empresa de mensajes en el árbol | Muy bien: falta también como rama. Es la misma falla vista desde otro lado |
