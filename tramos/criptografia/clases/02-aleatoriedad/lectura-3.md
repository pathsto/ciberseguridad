# ¿Alcanza para recuperar una cuenta?

## Depende de cómo se puede probar

Un código de seis dígitos tiene un millón de valores: casi 20 bits. Una computadora los recorre en un momento. Y sin embargo se usan todos los días, y bien usados sirven. La diferencia está en **quién cuenta los intentos**.

**El código se escribe junto con la cuenta.** La persona pone su correo y después el código. El sistema sabe de qué cuenta se trata y puede cortar después de unos pocos errores. La guía de identidad del NIST pide al menos seis dígitos y un límite de fallos seguidos por cuenta, que no pase de 100. Con 100 intentos distintos sobre un millón, la chance de acertar es de 1 en 10.000.

**El enlace trae solo el token.** Si alguien prueba un token inventado, no hay ninguna cuenta a la que anotarle el error. Y alcanza con acertar **cualquiera** de los que están pendientes. Si hay 500 pedidos abiertos y los tokens fueran de seis dígitos, acertaría en promedio 1 de cada 2.000 intentos. Por eso un enlace tiene que valer por su tamaño.

## La regla de esta clase

Para recuperar una cuenta, un token tiene que cumplir las tres:

1. **Sale de un generador para secretos**, como `secrets`.
2. **Alcanza para su uso:**
   - código que se escribe junto con la cuenta: un millón de valores o más, con límite de fallos por cuenta;
   - enlace que trae solo el token: 128 bits o más.
3. **Se usa una sola vez y vence.** Si va por correo, en 24 horas como mucho.

¿De dónde salen los números? Los seis dígitos, el límite y las 24 horas, de la SP 800-63B-4 del NIST, que obliga a organismos federales de Estados Unidos y para los demás es una referencia. Los 128 bits son una decisión de esta clase, más exigente que el NIST, que también permite mandar un código de seis dígitos en un enlace si hay tope de fallos. Un enlace que trae solo el token no tiene a qué cuenta anotarle los fallos. ¿Por qué 128? La guía de OWASP para recuperar contraseñas dice «suficientemente largo», sin un número, y tomamos el mínimo que otra guía de OWASP da para un token de sesión guardado en el servidor. La documentación de Python va más lejos y habla de 256. Otra organización puede fijar otro número; lo que no puede es dejar de contarlo.

## Lo que el tamaño no arregla

Un token de 128 bits no se adivina. Pero se puede **copiar**: queda en el correo, en el historial del navegador, en una captura de pantalla. Contra eso no hay bits que alcancen. Para eso está el punto 3: si ya se usó o ya venció, quien lo encuentra no puede hacer nada.

Hay otro límite que se escapa. El tope de fallos es **por cuenta**. Quien prueba 100 códigos en cada una de 10.000 cuentas hace un millón de intentos sin pasarse en ninguna, y acierta en promedio una vez. No arruina la regla, pero dice qué más hay que mirar: los fallos de todas las cuentas juntas.

## Decidilo sin ayuda

El taller recibe tres propuestas. Aplicá la regla a cada una, con la cuenta hecha:

- un enlace con 12 dígitos hexadecimales de `secrets`, que vence en una hora y sirve una vez;
- un código de 7 dígitos de `secrets`, que se escribe después del correo, con 10 fallos como máximo, que vence en 15 minutos y sirve una vez;
- un enlace con 64 dígitos hexadecimales que salen del SHA-256 del número de cliente, que vence en una hora y sirve una vez.

## Para llevarte

- Un token vale por los valores que habría que probar, no por su largo ni por lo raro que se ve.
- Para un secreto, `secrets`. `random` es para simular.
- Una búsqueda que no encuentra descarta lo que probó, y nada más.
- El tamaño frena a quien adivina. Que venza y sirva una sola vez frena a quien lo copia.

> **Fuente:** seis dígitos como mínimo y 24 horas por correo, del §4.2.1.2 de la [SP 800-63B-4](https://pages.nist.gov/800-63-4/sp800-63b.html) del NIST; el tope de 100 fallos, del §3.2.2 (solo enlace). Azar seguro, largo suficiente, un solo uso y vencimiento, de [Forgot Password Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Forgot_Password_Cheat_Sheet.html); los 128 bits, de «Server-Side Session Token Storage» en [Session Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html). Las dos son del equipo de OWASP Cheat Sheet Series, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: traducción, selección y la regla de tres puntos, que es propia. Los 256 bits, de la documentación de [secrets](https://docs.python.org/es/3/library/secrets.html) (solo enlace). El caso y las cuentas son propios.
