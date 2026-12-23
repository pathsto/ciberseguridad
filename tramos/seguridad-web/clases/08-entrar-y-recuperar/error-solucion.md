# Solución: las notas sobre las dos puertas

Las equivocadas son la **2**, la **7** y la **9**.

## Las tres equivocadas

**2. Mil cuentas son mil cuentas de fallos distintas.** Cada nombre suma un solo fallo, y la espera empieza en el tercero. **Evidencia:** la tabla de reglas de la parte 3: los tres primeros fallos de cada nombre contestan 401. **Prueba mínima:** un intento con la misma clave equivocada para `ana`, `bruno`, `tomas` y `carla`. Los cuatro contestan 401; si el límite lo frenara, alguno contestaría 429. **Qué hacía falta para darse cuenta:** preguntarse qué se repite. En ese ataque se repite la contraseña, y el límite cuenta nombres.

**7. Media hora alcanza para usarlo otra vez.** El enlace queda en el correo y en el historial del navegador. Sin gastarlo, quien lo encuentre a los 10 minutos cambia la clave que `ana` acaba de elegir. **Evidencia:** la regla «una sola vez» de la parte 4, y la aplicación del comienzo, que acepta el mismo enlace dos veces. **Prueba mínima:** usar el enlace con una clave, usarlo de nuevo con otra sin adelantar el reloj, y entrar. Tiene que entrar la primera; si nadie lo gasta, entra la segunda. **Qué hacía falta:** separar dos riesgos. El vencimiento limita cuánto tiempo sirve; gastarlo limita cuántas veces.

**9. La página no muestra qué se escribió.** Está hecha justamente para no decir nada. Una aplicación que escribe un mensaje de más daría la misma página. **Evidencia:** los mensajes están en el archivo, no en la respuesta. **Prueba mínima:** pedir el enlace para los dos nombres y contar los renglones del archivo: tiene que haber uno, para `ana@correo.example`. **Qué hacía falta:** mirar dónde queda el efecto. Que para el inventado no haya mensaje es cierto en esta aplicación; lo equivocado es decir que la página lo muestra.

## Las correctas que se les parecen

- **1** pide mirar lo que la página no dice, que es lo que le falta a la **9**.
- **3** y **4** hablan del límite con un solo nombre, que es lo que este límite sí cuida. La **4** dice «podría», y con esa regla cambiada sería así: cada intento volvería a empezar la espera.
- **5** es correcta. Con un código corto, de seis números por ejemplo, no alcanzaría: se pueden calcular los hashes de todos.
- **6** es correcta: la aplicación le pregunta la hora a la función que le da la prueba.
- **8** es correcta y no promete de más: habla de esa cabecera y de esa prueba, y miró el mensaje, que es donde queda el efecto.
