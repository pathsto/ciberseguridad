# La ficha: que otra persona pueda seguir (8 min)

Quien atiende un aviso muchas veces no es quien escribió la regla. Puede ser alguien de otro turno, o vos dentro de seis meses. La **ficha** es una hoja corta que le ahorra adivinar. Tiene ocho partes, después del número de aviso:

| Parte | Qué contesta | Se nota que falta cuando dice |
| --- | --- | --- |
| Observado | Qué muestran los registros, desde qué hora y cuánto | «Actividad sospechosa» |
| No se sabe | Qué parte de la historia no está en ningún archivo | «Nada» |
| Equipo | Cuál es y para qué sirve | «Un servidor» |
| Dueño | Quién responde por ese equipo | «Sistemas», si ahí trabajan seis personas |
| Registros | Qué renglones mirar, por su identificador | «Los registros del servidor» |
| Primer paso | Qué se hace primero y cómo se deshace | «Investigar» |
| Cierra | Qué hay que ver para darlo por terminado | «Cuando se normalice» |
| Escala | A quién se llama y qué tiene que pasar | «Si empeora» |

**Escalar** es sumar a alguien con más recursos o con permiso para decidir algo que vos no podés.

## El primer paso se tiene que poder deshacer

Al principio se sabe poco, y es fácil equivocarse. Por eso el primer paso es uno que frene o averigüe algo **y que se pueda volver atrás**. Cortar el paso entre dos equipos se deshace sacando la regla. Reinstalar una computadora no: borra el disco y, con él, los registros que explicaban qué pasó.

«Se puede deshacer» no quiere decir «no cuesta nada». Cortar una conexión puede frenar el trabajo de alguien. La ficha dice qué se interrumpe.

## Un ejemplo para completar

**Caso ficticio.** Es el aviso 2 de la fábrica de paraguas:

> - **Observado:** entre las 17:05 y las 17:14, 60 intentos fallidos con la cuenta `ventas` en `pedidos`, desde `198.51.100.9`. A las 17:14:20, uno entró (renglón S61). Desde ahí, una factura por segundo (S62 a S410).
> - **No se sabe:** quién usa esa sesión ni cómo consiguió la contraseña.
> - **Equipo:** `pedidos`, que guarda pedidos y facturas.
> - **Dueño:** Amparo, interno 14.
> - **Registros:** S01 a S410 de `sesiones.csv`.
> - **Primer paso:** suspender la cuenta `ventas` y cerrar su sesión. Se deshace activándola otra vez. Mientras tanto, nadie carga pedidos con esa cuenta.
> - **Cierra:** …
> - **Escala:** a Berta, de dirección, si las descargas siguen con la cuenta suspendida o si Amparo confirma que esa sesión no es de nadie de la fábrica.

Falta «Cierra». Antes de seguir, escribí una versión. Tiene que nombrar **algo que se pueda ir a mirar**, no una sensación. «Cuando esté todo tranquilo» deja la decisión en el humor de quien lee.

Una prueba rápida para cualquier parte: leela como si no hubieras estado. Si te preguntás «¿cuál?», «¿quién?» o «¿cuánto es mucho?», todavía falta un dato.

> **Fuente:** seguir el estado de cada incidente, con su resumen y los pasos que vienen, y la diferencia entre sumar recursos y subir de nivel salen de [SP 800-61r3](https://doi.org/10.6028/NIST.SP.800-61r3), RS.MA, R3, y RS.MA-04, del NIST, dominio público en Estados Unidos. Cambios: síntesis en español. Acá usamos «escalar» para las dos cosas. Las partes de la ficha y el caso son propios.
>
> **Solo consulta:** [99% False Positives](https://www.usenix.org/system/files/sec22-alahmadi.pdf), §7.3, de Bushra A. Alahmadi y colegas, en inglés. En sus entrevistas, analistas cuentan que a los avisos les falta contexto: para qué se usa un equipo, dónde está y de quién es. Paráfrasis.
