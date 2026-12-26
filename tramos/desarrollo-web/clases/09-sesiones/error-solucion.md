# Solución: la nota sobre las sesiones

Las equivocadas son la **3**, la **6** y la **8**.

## Las tres equivocadas

**3. `HttpOnly` es un pedido al navegador.** Un programa propio arma la cabecera `Cookie` como cualquier otra. **Evidencia:** toda la parte 4. `pedir.py` no es un navegador, y con `--token` recibió la lista. **Prueba mínima:** entrar, copiar el token de `Set-Cookie`, que dice `HttpOnly`, y correr `python pedir.py GET /arreglos --token TOKEN`: 200. **Qué hacía falta:** separar quién puede leer la cookie de quién puede mandarla.

**6. La hora se escribe al entrar.** `abrir` guarda `vence_en` con los minutos que valían en ese momento, y `quien` lee la fila, no la configuración. Las sesiones nuevas duran una hora; las que ya estaban, ocho. **Evidencia:** en `mirar.py`, cada fila tiene su propia hora. **Prueba mínima:** entrar, cambiar el 480 por 60, reiniciar y correr `python mirar.py`: la hora de esa fila es la misma. Para cortarlas hay que cambiar o borrar las filas. **Qué hacía falta:** preguntar cuándo se calcula un dato, además de dónde está.

**8. `SameSite=Lax` es una capa, no la defensa entera.** **Evidencia:** la hoja de OWASP dice que en la mayoría de las aplicaciones no reemplaza a una defensa propia, y nombra lo que deja pasar: los pedidos GET que llegan al seguir un enlace, los que salen de otro subdominio del mismo dominio y los navegadores que no lo aplican. **Prueba mínima:** en una carpeta vacía, guardar `otra.html` con `<form method="post" action="http://127.0.0.1:8091/salir"><button>Ver fotos</button></form>` y servirla con `python -m http.server 8092 --bind 127.0.0.1`. Entrar en la aplicación, abrir `http://127.0.0.1:8092/otra.html` en el mismo navegador y tocar el botón. La sesión se cierra, y su fila ya no está en `mirar.py`, aunque el formulario no es nuestro: para `SameSite`, otro puerto es el mismo sitio, y la cookie viaja. Con `localhost` en lugar de `127.0.0.1` en la segunda dirección ya es otro sitio: la cookie no viaja y la fila queda. Con `pedir.py` no alcanza: no es un navegador y no aplica `SameSite`. **Qué hacía falta:** no leer «protege contra» como «alcanza contra».

## Las correctas que se les parecen

- **4** habla del mismo atributo que la 3 y es correcta: dice lo que se le pide al navegador, y nada más. En la práctica, `document.cookie` no mostró `sesion`.
- **5** habla de vencimientos, como la 6, y es correcta: `quien` compara la hora. Es el caso 8.
- **1** es correcta: el servidor calcula el hash de lo que llega y busca ese valor.
- **2** es correcta: el `DELETE` filtra por el token de esa sesión.
- **7** es correcta, y la viste fallar en la parte 5.
- **9** es correcta: el salt hace que cada intento valga para una sola cuenta. No impide probar.

Los atajos no sirven: la 8 no tiene pareja, y las equivocadas no son las más largas ni las únicas que nombran un atributo.

> **Fuente:** qué deja pasar `SameSite`, de «Limitations of SameSite», en [Cross-Site Request Forgery Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html), y para qué sirve el salt, de «Salting», en [Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Que el puerto no cuenta para decidir el sitio, de [Site](https://developer.mozilla.org/en-US/docs/Glossary/Site), en el glosario de MDN, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/deed.es). Cambios: traducción y resumen. El caso es propio. La prueba de la 8 se corrió en Chrome, en el laboratorio.
