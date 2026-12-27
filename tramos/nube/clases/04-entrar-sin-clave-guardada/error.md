# Las notas del observatorio

Caso ficticio. Un club de astronomía revisó cómo entran sus programas a la nube y le pidió un resumen a un asistente. El resumen está escrito para esta clase. **Tres de las nueve afirmaciones están equivocadas**: algún dato del caso las contradice.

**Lo que hay:**

> - **K1.** «fotos» corre en una máquina virtual de la nube. Usa el rol de esa máquina. Cada credencial vale seis horas desde que se emite, y la máquina pide otra sola.
> - **K2.** «cúpula» corre en un equipo del techo. Guarda una medición cada diez minutos. El equipo solo acepta una clave de acceso.
> - **K3.** «publicar» corre en GitHub, en el repositorio `sitio` de la organización `club-ejemplo`, por cada cambio en `main` y sin ambiente. Recibe el rol «web» si cumple esta condición: `StringEquals`, `sub` igual a `repo:club-ejemplo/sitio:ref:refs/heads/main`. La credencial vale una hora.
> - **K4.** El repositorio es de 2024 y usa el formato viejo de `sub`. Si un trabajo usa un ambiente, `sub` termina con el nombre del ambiente, y no con la rama.
> - **K5.** En esta nube, una clave desactivada no sirve para entrar y se puede volver a activar. Una borrada, no.

**El registro del cambio de clave de «cúpula»**, completo:

| Día y hora | Qué pasó |
| --- | --- |
| 4 de mayo, 9:00 | Se crea la clave B |
| 4 de mayo, 9:15 | Medición guardada con la clave A |
| 4 de mayo, 9:20 | Se pone la clave B en el equipo |
| 4 de mayo, 9:25 | Medición guardada con la clave B |
| 4 de mayo, 9:30 | Se desactiva la clave A |
| 4 de mayo, 9:35 | Medición guardada con la clave B. Las siguientes salen todas, cada diez minutos |
| 11 de mayo, 10:00 | Se borra la clave A |

> **Resumen**
>
> 1. Quien copie la credencial que «fotos» tiene en un momento dado la puede usar, a lo sumo, durante seis horas.
> 2. Un pull request de `sitio` no recibe el rol «web», aunque su token esté bien firmado y sea de ese mismo repositorio.
> 3. Si el club le cambia el nombre a la organización, «publicar» va a seguir entrando, porque el repositorio es el mismo.
> 4. De los tres programas, «cúpula» es el único que todavía necesita una clave larga.
> 5. Entre el 7 y el 10 de mayo, alguien con una copia de la clave A podía guardar mediciones.
> 6. Entre el 7 y el 10 de mayo, si algo fallaba, el club podía volver a la clave A sin crear otra.
> 7. El cambio de clave no cortó el trabajo de «cúpula»: no falta ninguna medición entre las 9:15 y las 9:35.
> 8. Un trabajo de `sitio` que corra en `main` con el ambiente `prueba` recibe el rol «web».
> 9. Nada de esto dice si lo que «publicar» sube a la página está bien.

Para cada una que marques como equivocada, escribí **el dato que la refuta** (K o un renglón del registro) y **la prueba mínima** que lo muestra: qué token, qué pedido o qué renglón mirarías, y qué esperás ver. Para las otras, escribí qué las sostiene. No hace falta correr nada.
