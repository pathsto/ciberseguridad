# Quién tiene la clave

## La misma cuenta para calcular y para comprobar

La cuadra comprueba un aviso haciendo la misma cuenta que hizo la sucursal, con la misma clave. Entonces **quien puede comprobar un MAC también puede fabricarlo**. No hay una clave para mirar y otra para escribir.

Eso cambia la pregunta. Cuando un MAC pasa, no preguntes «¿quién dice que es?». Preguntá **«¿quiénes tienen esta clave?»**. La respuesta es esa lista entera, y también quien se la haya copiado a alguno.

## El caso, con una razón para completar

La panadería empezó con una sola clave, igual en los tres lugares. Llega un aviso que dice `"sucursal":"puerto"`, y el MAC pasa.

- **¿Lo pudo escribir el puerto?** Sí: tiene la clave.
- **¿Lo pudo escribir la sucursal del centro?** Sí: tiene la misma, y nada le impide poner «puerto» en el texto. El MAC cubre esa palabra, así que nadie sin la clave la cambió después; no dice que sea cierta.
- **¿Lo pudo escribir la cuadra?** Completá la razón.
- **¿Alguien sin la clave?** No, mientras la clave no se haya copiado.

Ahora la panadería reparte **una clave por sucursal**. La del puerto está en el puerto y en la cuadra; la del centro, en el centro y en la cuadra. La cuadra mira de qué sucursal dice venir el aviso y comprueba con esa clave. Ese nombre todavía no está comprobado: sirve solo para elegir la clave, y si es falso, el MAC no pasa. Completá la tabla con sí o no:

| ¿Quién puede hacer un aviso que diga «puerto» y pase? | Una sola clave | Una clave por sucursal |
| --- | --- | --- |
| El puerto | sí | |
| El centro | sí | |
| La cuadra | | |

Vas a encontrar las respuestas al comienzo de la próxima lectura.

## Entre dos alcanza, ante un tercero no

Con una clave que tienen solo dos, el MAC sirve muy bien **entre ellos**. Si la cuadra sabe que ella no escribió el aviso, y la clave no se copió, tuvo que ser el puerto. Por eso la guía de OWASP puede decir que así se confirma que un aviso vino de quien lo manda: supone una clave para cada enlace.

Pero la cuadra no puede usarlo para convencer a otra persona. Si el puerto dice «yo no mandé eso», quien escucha sabe que la cuadra también pudo calcularlo. Para mostrarle a un tercero quién aprobó algo hace falta una firma digital, donde quien comprueba no puede fabricar.

## Cuidar la clave

Todo descansa en que la clave la tengan los que tienen que tenerla.

- **Que salga del azar y sea larga.** No una palabra ni el nombre del negocio. 32 bytes es un buen valor para empezar. El documento que define HMAC desaconseja usar una más corta que el resultado del hash, que con SHA-256 son 32 bytes. En Python: `secrets.token_bytes(32)`.
- **Que no quede a la vista.** Ni adentro del programa ni en los registros.
- **Si alguien la copió, se cambia ya** y se deja de aceptar la vieja en ese momento. Mientras la cuadra la acepte, quien la copió puede fabricar avisos. En un cambio planeado, sin sospecha de copia, sí se pueden aceptar las dos por un rato para no perder ninguno.

## Comparar sin dar pistas

Para comparar el MAC que llegó con el calculado, Python trae `hmac.compare_digest`. Contesta lo mismo que `==`: iguales o distintos. La diferencia está en el tiempo. `==` puede terminar apenas encuentra una diferencia, y quien mida muchas respuestas podría deducir cuánto acertó. `compare_digest` está hecha para que el tiempo no dependa de dónde está la diferencia. Como la respuesta es la misma, una prueba que solo mira el resultado no nota cuál usaste: hay que leer el programa.

> **Fuente:** que cada enlace lleve su clave, los 32 bytes, qué hacer si se copia y no usar `==`, adaptado de «Signature Verification», «Secret Management» y «Secret Rotation», en [Webhook Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Webhook_Security_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: traducción, resumen y caso propio. El largo de la clave, del §3 del [RFC 2104](https://www.rfc-editor.org/rfc/rfc2104.html), y `compare_digest`, de la [documentación de Python](https://docs.python.org/es/3/library/hmac.html); los dos solo se enlazan.
