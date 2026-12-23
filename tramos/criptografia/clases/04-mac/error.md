# La guía para la sucursal nueva

Caso ficticio. La panadería va a abrir otra sucursal, y alguien le pidió a un asistente una guía para conectarla. La guía está escrita para esta clase. El receptor de la cuadra funciona como el que completaste en el laboratorio, y cada sucursal comparte con la cuadra una clave propia. La guía es ordenada y suena segura. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: un aviso, o una serie de avisos, y qué esperás que dé. Para las correctas, escribí qué las sostiene. No hace falta correr nada: alcanza con escribir la prueba.

> **Guía para conectar una sucursal**
>
> 1. Si un aviso pasa con la clave de la sucursal nueva, lo pudo calcular la sucursal, la cuadra o quien haya copiado esa clave.
> 2. El número de aviso puede viajar al lado del cuerpo, fuera de lo que cubre el MAC: si alguien lo cambia, el aviso no pasa.
> 3. Dos avisos de cuatro bandejas de figaza pueden llevar MAC distintos y ser auténticos los dos.
> 4. Si el programa que recibe ordena el JSON antes de comprobar el MAC, puede rechazar avisos que nadie alteró.
> 5. Con la hora adentro del aviso y un margen de cinco minutos, no hace falta guardar los números.
> 6. Si un MAC no pasa, no anotes el número de ese aviso: el verdadero todavía puede llegar.
> 7. Cambiar `==` por `compare_digest` no cambia qué avisos pasan, así que ninguna prueba de las que tenemos va a notar la diferencia.
> 8. Si sospechás que alguien copió la clave, creá otra y aceptá las dos por una semana, así no se pierde ningún aviso.
> 9. Un aviso puede pasar todos los controles y pedir una cantidad equivocada, porque en la sucursal la escribieron mal.

Quien conecte la sucursal va a seguir la guía al pie de la letra: lo que no corrijas, lo va a hacer.
