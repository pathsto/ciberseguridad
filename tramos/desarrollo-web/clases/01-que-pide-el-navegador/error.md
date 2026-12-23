# La guía para mantener la página

Caso ficticio. Damián mantuvo la página de los arreglos, la misma de la práctica, y deja esta guía para quien siga. La servía con `http.server`, y ahora empieza una aplicación que también va a guardar datos. Está ordenada y suena segura. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: qué harías en el laboratorio y qué esperás ver. Para las correctas, escribí qué la sostiene.

> **Guía para mantener la página de los arreglos**
>
> 1. En una primera visita, el navegador pide primero el HTML: hasta leerlo no sabe qué otros archivos le hacen falta.
> 2. Para mostrar la página no hace falta pedir `nuevo.html`, aunque el HTML lo nombre: es un enlace.
> 3. Si un archivo no aparece en el registro de una visita, la página no lo usó: se puede borrar.
> 4. Un 304 quiere decir que la copia que tiene el navegador sigue sirviendo, y que el archivo no volvió a viajar.
> 5. Si `estilos.css` da 404, el texto y el plano se siguen viendo, porque cada pedido tiene su propia respuesta.
> 6. Un 404 de `/favicon.ico` avisa que en alguno de nuestros archivos quedó mal escrita una dirección.
> 7. Que un GET deje una línea en el registro del servidor no lo hace menos seguro, en el sentido que usa HTTP.
> 8. En la aplicación nueva, «Borrar» puede ser un enlace común, siempre que el servidor compruebe quién lo pide.
> 9. Repetir un POST puede no cambiar nada más, pero eso depende de la acción: el navegador no tiene cómo saberlo.

Quien reciba la página va a seguir esta guía al pie de la letra: lo que no corrijas, lo va a hacer.
