# La guía para la segunda notebook

Caso ficticio. El taller va a comprar otra notebook para Elvio, y alguien le pidió a un asistente una guía de respaldo. Las dos notebooks usan los programas del laboratorio: la misma clave pública, el mismo info con el nombre del archivo y la misma carpeta compartida, donde puede escribir más gente. La guía está escrita para esta clase. Es ordenada y suena segura. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: uno o más comandos del laboratorio y qué esperás que den. Para las correctas, escribí qué las sostiene. No hace falta correr nada: alcanza con escribir la prueba.

> **Guía de respaldo para la notebook de Elvio**
>
> 1. La notebook de Elvio puede llevar la misma clave pública que la de Odilia: con ella no se abren las copias de ninguna de las dos.
> 2. Quien mira la carpeta compartida sin ninguna clave puede saber cuánto mide cada original, aunque no lo pueda leer.
> 3. Si una copia abre con la clave del taller, la hizo la notebook de Odilia o la de Elvio.
> 4. Que dos copias del mismo archivo sean distintas no dice que el original haya cambiado: cada copia sale distinta.
> 5. Si alguien pone la copia de medidas en el lugar de la de visitas, el taller no la abre, porque el info lleva el nombre del archivo.
> 6. Como el info lleva el nombre del archivo, tampoco abre una copia vieja de visitas puesta en el lugar de la nueva.
> 7. Si se pierde la mitad X25519 de la clave privada y no hay otra guardada, las copias que ya existen no abren más.
> 8. Si alguien copia la clave privada del taller, con crear claves nuevas las copias anteriores vuelven a estar protegidas.
> 9. Cuando una copia da `InvalidTag`, ese resultado solo no dice si cambió la copia, la clave o el info.

Elvio va a seguir la guía al pie de la letra: lo que no corrijas, lo va a hacer.
