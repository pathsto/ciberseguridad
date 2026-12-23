# Solución: la guía para el cartel de la otra orilla

Las equivocadas son la **2**, la **5** y la **7**.

## Las tres equivocadas

**2. Un comando suelto no necesita terminal.** La primera mitad es cierta: `restrict` niega la terminal. La segunda no se sigue de la primera. **Evidencia y prueba mínima:** en la parte 3, con la fila C, `ssh … esclusa 'echo hola'` contesta `hola`. **Qué hacía falta:** `command`, que es la opción que decide qué se ejecuta.

**5. El vencimiento se mira al entrar.** La página `sshd(8)` dice que después de esa fecha la clave no se acepta. No dice nada de las sesiones abiertas. **Evidencia y prueba mínima:** entrar con una clave sin `command` que vence dentro de unos segundos, por ejemplo con `expiry-time` hasta los segundos, y esperar. La sesión sigue contestando, y una entrada nueva se rechaza. Lo probamos en el laboratorio. Es lo mismo que pasó en la parte 5 al borrar el renglón de la tablet. **Qué hacía falta:** buscar la sesión y cerrarla.

**7. `sshd -T` lee los archivos.** Muestra qué valdría si el servidor los leyera ahora. El que está andando usa lo que leyó al arrancar o en la última recarga. **Evidencia y prueba mínima:** cambiar `PasswordAuthentication` en el archivo que gana y correr `sshd -T` sin recargar: ya muestra el valor nuevo, y un cliente todavía recibe el trato anterior. **Qué hacía falta:** recargar y probar con un cliente. `sshd -T` sirve para saber qué archivo gana.

## Las correctas que se les parecen

- **1** es correcta: el comentario sirve para las personas. En la parte 5, dos claves distintas tenían el mismo.
- **3** es correcta: es la fila B. El reenvío no ejecuta ningún comando, y `command` no lo frena.
- **4** es correcta: una fecha sin hora son las 00:00 de ese día. Al mediodía ya pasó.
- **6** es correcta: `authorized_keys` se lee en cada entrada. Lo que se recarga son los cambios de `sshd_config`.
- **8** es correcta: con el mismo comentario, solo la huella los distingue.
- **9** es correcta: puede pedirla por `KbdInteractiveAuthentication`. Lo muestra la prueba de la lectura 3.

Los atajos no sirven acá: las equivocadas no son las más largas, y la 1 y la 8, que hablan las dos de cómo reconocer una clave, son correctas.
