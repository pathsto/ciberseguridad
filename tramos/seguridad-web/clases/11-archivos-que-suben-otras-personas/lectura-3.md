# Devolver un archivo ajeno

Para comparar con tu tabla de la lectura 2: `frente.png.html` no entra, porque la extensión es la última, `.html`. `hoja.pdf` tampoco: la extensión está, y la firma es la de otro formato. `IMG_0001.JPG` entra, si la extensión se pasa a minúsculas.

## Dos ideas que hacen falta

- **De quién es.** Haber entrado con tu cuenta no te da permiso sobre todos los datos. Cada vez que se busca uno, el servidor comprueba que sea de la cuenta que guarda la sesión.
- **Texto ajeno que se ejecuta.** Si una página del sitio trae código que escribió otra persona, corre en el navegador de quien la abre, con los permisos de esa página. Se llama *cross-site scripting*, o XSS.

Un archivo junta las dos. Si alguien sube una página HTML y el taller la devuelve como `text/html`, el navegador la abre como una página **del taller**, y su script corre ahí.

## Cuatro decisiones al devolver

**1. ¿De quién es?** El archivo es de una reparación, y la reparación, de una cuenta. Se comprueba en cada pedido. La carpeta privada no lo reemplaza: la ruta puede leerla, y le daría el archivo a quien lo pida.

**2. ¿Con qué tipo?** Con el que decidió el servidor al recibirlo. El navegador usa `Content-Type` para saber qué hacer. Si ahí viaja el tipo que declaró quien subió, esa persona decide cómo se abre.

**3. ¿Puede adivinar?** A veces un navegador mira el contenido y supone otro tipo. Esta cabecera se lo impide:

```text
X-Content-Type-Options: nosniff
```

Le dice que respete el tipo que recibió. Sirve si ese tipo está bien. No corrige uno equivocado: ordena respetarlo.

**4. ¿Se muestra o se descarga?**

```text
Content-Disposition: attachment; filename="archivo-8.pdf"
```

Con `attachment`, el navegador descarga el archivo en lugar de mostrarlo como parte del sitio. El taller muestra solo las fotos permitidas, y todo lo demás se descarga. Que algo se pueda **recibir** no quiere decir que haga falta **mostrarlo**.

## Qué queda sin resolver

Una foto verdadera puede traer otra cosa pegada detrás. Empieza con la firma, se ve bien y pasa todas las reglas de esta clase. La firma dice cómo **empieza** el archivo. No dice nada del resto.

Entonces, después de estos arreglos, ¿qué se puede afirmar? Que el archivo no elige su lugar en el disco, que no llega a otra cuenta por esta ruta y que el navegador no lo abre como página. No se puede afirmar que sea sano. Quien descarga el PDF lo abre con otro programa, y ahí manda ese programa.

Para bajar ese riesgo hay más capas, y ninguna alcanza sola:

- abrir la foto y volver a escribirla con un programa de imágenes, que también tiene que estar al día y con límites, porque trabaja con datos ajenos;
- pasar un antivirus;
- servir los archivos desde otro equipo, separado de la aplicación.

Tampoco se arregla solo lo que entró **antes**. Los archivos viejos siguen en la carpeta de siempre, con el tipo que declaró quien los subió.

## Para decidir sin ayuda

Caso ficticio. Una biblioteca de semillas deja subir fotos de plantas y fichas en `.txt`. Comprueba de quién es cada archivo, manda el tipo de su lista y `nosniff`. Las fichas se muestran en el navegador. Alguien propone aceptar también `.html`, «porque las fichas quedarían más lindas y ya tenemos `nosniff`».

Antes del chequeo, escribí qué haría `nosniff` con esas fichas, qué correría en el navegador de quien las abre y qué cambio permitiría recibirlas sin mostrarlas como parte del sitio.

## Para llevarte

- El nombre, el tipo y el contenido los manda quien sube. El lugar, el nombre en el disco y el tipo de la respuesta los elige el servidor.
- Entra lo que está en la lista: la extensión y los primeros bytes tienen que coincidir.
- Un «no» se comprueba en la respuesta y en el disco.
- Al devolver: de quién es, tipo del servidor, `nosniff` y descarga para lo que no sea una foto permitida.
- La firma muestra cómo empieza un archivo, no que sea sano.

> **Fuente:** qué hace `nosniff`, de [X-Content-Type-Options](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/X-Content-Type-Options), y qué hace `attachment`, de [Content-Disposition](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Disposition), las dos de colaboradores de MDN, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/deed.es). Que la firma no alcanza sola, y las otras capas, de «File Signature Validation», «File Content Validation» y «File Storage Location» en [File Upload Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html), de OWASP Cheat Sheets Series Team, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen con palabras propias. Los casos son propios.
