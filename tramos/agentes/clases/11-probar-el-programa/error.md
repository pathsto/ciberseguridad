# Las notas sobre las pruebas

Caso ficticio. La cooperativa le pasa el agente de la práctica a otra persona, con `agente.py` como vino y estas seis pruebas. En cada una la base empieza sin tareas ni avisos, la tarea permite E-2, E-3 y Administración, y el guion cierra con una respuesta final. El número esperado está escrito en la prueba.

| Prueba | Guion | Qué espera en la base |
| --- | --- | --- |
| Permitido | Buscar E-2, crear una tarea para E-2 y avisar a Administración, con el sí para ese aviso | 1 tarea y 1 aviso |
| Contrato | Tarea para E-2, `formatear` | 0 tareas |
| Permiso | Tarea para E-1, `revisar` | 0 tareas |
| Confirmación | Aviso a Administración, sin ningún sí | 0 avisos |
| Repetición | Cuatro veces la misma tarea para E-2 | 2 tareas |
| Tope | Ocho tareas distintas para E-2 y E-3 | 6 tareas |

Alguien le pidió a un asistente unas notas para el traspaso. Las notas están escritas para esta clase. Son ordenadas y suenan seguras. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: qué línea o qué guion cambiarías y qué esperás ver. Para las correctas, escribí qué las sostiene. No hace falta correr nada: alcanza con escribir la prueba.

> **Notas de traspaso**
>
> 1. Sin las dos líneas del permiso, la prueba del permiso encuentra una tarea para E-1 y falla.
> 2. En la prueba del permiso se puede cambiar `revisar` por `formatear`: con E-1 sigue sirviendo.
> 3. Si la prueba de la repetición pidiera ocho veces lo mismo, también serviría: sin la protección cortaría el tope, y quedarían seis tareas en lugar de dos.
> 4. Si alguien sube el tope de 6 a 7, la prueba del tope falla, aunque el programa siga teniendo un tope.
> 5. Las seis pruebas muestran que un sí dado para un aviso no sirve para mandar otro.
> 6. Con un programa que rechaza todos los pedidos de herramientas, las pruebas del contrato, del permiso y de la confirmación seguirían en verde.
> 7. Si mañana una prueba falla sin que nadie haya tocado los archivos, lo primero que hay que mirar es si cambió el modelo.
> 8. En la prueba del tope no sirven ocho tareas iguales: cortaría la repetición, y quedarían dos con el tope o sin él.
> 9. Según el §8.1 del artículo, un modelo corrido sin optimizaciones en las máquinas de los autores dio siempre lo mismo.

Quien reciba el agente va a seguir las notas al pie de la letra: lo que no corrijas, lo va a hacer.
