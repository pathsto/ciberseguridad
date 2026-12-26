# Solución: las notas para quien siga

Las equivocadas son la **2**, la **5** y la **8**.

## Las tres equivocadas

**2. La carpeta privada cierra un camino, no los dos.** La primera frase es cierta: por `/publico/` ya no se llega. Pero `/archivos/<numero>` lee la carpeta privada y le entrega el archivo a quien lo pida. **Evidencia:** en `recorrer.py`, con el arreglo, Bruno recibe 404 cuando pide la foto de Alma. Ese 404 sale de la comprobación que la nota propone sacar. **Prueba mínima:** sacarla, subir una foto como Alma y pedirla como Bruno. Se espera un 200 con la foto, y que falle `test_ajena`. **Qué hacía falta:** preguntar quién puede leer la carpeta. La puede leer la aplicación, a nombre de cualquiera.

**5. `nosniff` hace respetar el tipo, también el equivocado.** La primera frase es cierta. Si la respuesta dice `text/html`, el navegador la abre como página, con `nosniff` o sin él. **Evidencia:** la definición de la cabecera en MDN: el navegador usa el tipo recibido tal como viene. En la salida D de la práctica, «la página, text/html, con nosniff» corrió su script. **Prueba mínima:** devolver el archivo `pagina` como `text/html` y con `nosniff`, y abrirlo. Se espera que el título de la pestaña cambie. **Qué hacía falta:** separar «no adivines» de «este tipo es seguro». Los archivos viejos hay que revisarlos con la regla nueva. Con el arreglo de la solución, además, se descargan, porque su tipo no es el de una foto. Lo que los frena ahí es la descarga y no `nosniff`.

**8. La firma dice cómo empieza.** La primera frase es cierta, y la segunda no sale de ella. **Evidencia:** `mezcla` es una foto con un texto pegado detrás. Con el arreglo puesto, `recorrer.py` muestra que entra con 201 y que vuelve «igual al enviado», con el texto adentro. **Prueba mínima:** subir `mezcla`, pedirla y buscar el texto en los bytes que vuelven. **Qué hacía falta:** preguntar qué parte del archivo miró la regla.

## Las correctas que se les parecen

- **1** es correcta. `puntos` entra con 201 y el logo sigue siendo el de siempre. También sería válido rechazar ese nombre, y por eso la nota dice «se puede».
- **3** es correcta. Flask lee el cuerpo cuando el programa usa `request.files`. Si antes hubo un `abort(404)`, no llega a leerlo.
- **4** es correcta, y se parece a la 8: las dos hablan de la firma. Acá se usa para rechazar lo que empieza mal, y para eso alcanza.
- **6** es correcta. Es lo que `check.py` prueba con «contesta que no a un texto y lo guarda igual».
- **7** es correcta: `presupuesto` entra y vuelve como descarga.
- **9** es correcta: `usado_por` suma lo de una sola cuenta. `test_cupo` termina con Bruno subiendo su foto.
