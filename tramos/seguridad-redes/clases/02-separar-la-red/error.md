# La nota para quien siga

Caso ficticio. La fonoteca eligió este plan. Cada zona es una subred, y el router descarta lo que no está escrito:

```text
zona escritorio: oficina, impresora
zona agente: agente
zona servidores: catalogo, archivo
zona sala: cabina
zona reserva: admin, copias
permite agente -> catalogo 443
permite oficina -> catalogo 443
permite cabina -> archivo 445
permite reserva -> servidores 22
```

Alguien le pidió a un asistente una nota para la persona que va a mantener la red. La nota se escribió para esta clase. Es ordenada y suena segura. Las tareas son las de `tareas.txt`. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: qué cambiarías en una copia del plan, qué cuenta harías y qué esperás ver. Para las correctas, escribí qué las sostiene. Alcanza con papel. Si querés correrlo, guardá el plan en `redes/nota.txt`.

> **Nota para mantener la red**
>
> 1. Desde `agente` también se alcanza `archivo`, aunque ninguna regla vaya de uno al otro.
> 2. Si un día `catalogo` no tiene que llegar a `archivo`, alcanza con no tener una regla entre los dos.
> 3. Quien tome `copias` puede abrir conexiones con los dos servidores: es el costo de que vaya a buscar los datos.
> 4. `catalogo` no puede empezar una conexión con `copias`, y su copia de cada noche se hace igual.
> 5. Si alguien borra grabaciones de `archivo`, la copia de esta noche las trae igual: `copias` no se alcanza.
> 6. Si `admin` pasa a la zona `agente` y conserva sus tareas, las copias vuelven a quedar al alcance del agente.
> 7. Mudar `cabina` a la zona `servidores` no corta ninguna tarea y le suma un equipo al alcance del agente.
> 8. Mudar `agente` a la zona `escritorio` no le suma nada a su alcance: usa el mismo servidor que `oficina`.
> 9. Que la cuenta dé bien no muestra que el router tenga cargadas estas reglas. Eso se prueba en la red.

La próxima persona va a trabajar con esta nota: lo que no corrijas, lo va a creer.
