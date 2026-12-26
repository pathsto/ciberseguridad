# Primero que deje de servir

## El orden

Encontraste una clave en un lugar donde no tenía que estar. Se puede borrar de ahí en un minuto. ¿Y las copias? No sabés cuántas hay ni quién las tiene. Hay una sola cosa que las inutiliza a todas a la vez: **que el servicio deje de aceptarla**.

OWASP ordena la respuesta así:

1. **Revocar** (*revoke*): decirle al servicio que esa clave ya no vale. Y comprobarlo: pedir algo con ella y ver el rechazo.
2. **Reemplazar**: emitir una clave nueva y dársela al programa que la necesita, por un camino que no la vuelva a mostrar.
3. **Borrar**: sacarla del código, del registro y de donde haya quedado.
4. **Mirar qué pasó**: quién tenía acceso, cuándo se usó y cuándo se había cambiado por última vez.

Entre el paso 1 y el 2, el taller se queda sin mandar avisos. Es un costo, y casi siempre conviene pagarlo: mientras la clave sirve, la puede usar cualquiera que la tenga. Cuando el cambio es de rutina y nadie de afuera pudo verla, el orden puede ser otro: se emite la nueva, se entrega y recién después se revoca la anterior, sin cortar nada.

Si en el paso 4 el servicio no muestra pedidos raros, eso no demuestra que nadie la copió. Demuestra que no hay un uso raro **en lo que quedó anotado**.

## ¿Y si se reescribe la historia?

Hay herramientas que rehacen todos los commits sin la clave. Los commits nuevos llevan otro número, y las copias que ya existían no se enteran. GitHub enumera dónde puede seguir: en los clones, en las copias del repositorio dentro del sitio y en páginas ya guardadas. También avisa que un compañero puede volver a subirla sin querer desde su copia vieja.

Por eso GitHub dice que, con el secreto ya revocado, en general no hace falta reescribir, y lo recomienda solo para **datos que no se pueden revocar**. Una clave se cambia. La dirección de una persona, no.

## Que no vuelva a escaparse

Una clave nueva puesta en el mismo lugar se escapa por el mismo camino. Cada lugar tiene su arreglo:

- **En el código.** Va en un archivo aparte que `.gitignore` nombra, `claves.env`, y el programa la lee al arrancar. En el repositorio queda `claves.ejemplo.env`, con los nombres y un valor de relleno. Hay otras maneras de entregarla, como un gestor de secretos.
- **En el navegador.** Ningún archivo aparte sirve: si llega al navegador, la ve quien lo maneja. El JavaScript le pide los datos **a tu servidor**, y tu servidor llama al servicio con la clave. Desde ese momento tu servidor decide a quién le contesta: esa ruta también lleva su control de permiso.
- **En el registro.** Se anota qué se pidió, sin la clave.

`.gitignore` evita que un archivo nuevo entre en Git. Si el archivo ya estaba guardado, nombrarlo ahí no lo saca.

## Que se note enseguida

Dos errores comunes al instalar: olvidarse de una clave, o copiar el archivo de ejemplo y no cambiarlo. Un programa que arranca igual falla después, cuando alguien lo usa. Peor es el que trae un valor por defecto escrito en el código: anda, y esa clave la conoce cualquiera que lea el repositorio.

**Si falta una clave, o si sigue la del ejemplo, la aplicación no arranca, y dice cuál es sin mostrar ningún valor.**

Y una prueba automática recorre las respuestas buscando la forma de una clave: las páginas, el JavaScript, las cabeceras y **las páginas de error**, que son las que nadie mira. Busca la forma, y no una clave en particular, porque la próxima que se escape va a ser otra. Muestra solo lo que recorre: el registro necesita su propia prueba.

## Para llevarte

- Preguntá quién pudo verla, no quién la vio. Lo que llega al navegador lo puede ver cualquiera que abra la página.
- Primero se revoca y se comprueba el rechazo. Borrar o reescribir la historia no toca las copias ajenas.
- Un detector reconoce formas. Un cero habla de lo que miró y de las formas que conoce.
- Sin clave, o con la del ejemplo, el programa no arranca.

> **Fuente:** el orden de la respuesta, adaptado de §9.2, «Remediation», en [Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Qué queda después de reescribir la historia y cuándo se recomienda, adaptado de [Eliminación de datos confidenciales de un repositorio](https://docs.github.com/es/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository), de GitHub, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: resumen, traducción y ejemplos propios. Que `.gitignore` no afecta a lo que Git ya sigue, de [gitignore](https://git-scm.com/docs/gitignore), del proyecto Git; solo se enlaza. El caso es propio.
