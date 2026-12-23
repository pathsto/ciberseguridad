# La guía para la próxima actualización

Caso ficticio. La cooperativa de apicultores quiere que cualquiera pueda actualizar el servidor, que es un Debian 13, y alguien le pidió a un asistente una guía. Está escrita para esta clase. Es ordenada y suena segura. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: un comando o una página, y qué esperás ver. Para las correctas, escribí qué las sostiene. No hace falta correr nada: alcanza con escribir la prueba.

> **Guía para actualizar el servidor**
>
> 1. Se puede bajar todo de un espejo ajeno: si alguien cambia ahí una línea firmada de `InRelease`, la firma no verifica.
> 2. Que la firma verifique no quiere decir que el programa esté libre de fallos.
> 3. Si el proyecto original corrigió un fallo en la 2.0 y nosotros tenemos la 1.9 de Debian, el arreglo nos falta.
> 4. Una revisión `deb13u9` es anterior a una `deb13u10`, aunque una lista ordenada como texto las muestre al revés.
> 5. La primera tabla del rastreador dice qué versión ofrece Debian. Cuál tenemos instalada se mira en el servidor.
> 6. Cuando `apt` termina sin errores, los servicios ya están usando los archivos nuevos.
> 7. En un mismo momento, dos servicios pueden estar usando dos versiones distintas de la misma biblioteca.
> 8. Si ningún proceso muestra `(deleted)`, el servidor tiene todos los arreglos publicados.
> 9. Reiniciar un servicio alcanza para que use la biblioteca nueva: no hace falta reiniciar la máquina.

Quien actualice va a seguir la guía al pie de la letra: lo que no corrijas, lo va a hacer.
