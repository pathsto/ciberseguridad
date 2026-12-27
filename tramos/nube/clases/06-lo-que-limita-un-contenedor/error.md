# Las notas sobre los subtítulos

Caso ficticio. Un cineclub corre «subtitulos» en un contenedor. Antes de dejarlo andando, le pidieron a un asistente unas notas sobre su configuración. Las notas están escritas para esta clase. **Tres de las nueve afirmaciones están equivocadas.**

**La ficha:**

> - **F1.** Lee cada video de `/srv/cineclub/videos` y escribe el archivo de subtítulos en `/srv/cineclub/listos`.
> - **F2.** Cuando termina uno, le pide a Docker que reinicie el contenedor «reproductor», para que aparezca. Lo hace desde que se instaló, con esta misma configuración, y anda.
> - **F3.** El programa salió de una página de internet. En el cineclub nadie leyó su código.
> - **F4.** Docker está instalado en la máquina como viene, y corre como root. La máquina tiene 8 GB de memoria.

**La configuración**, con todos los campos que mira la clase:

```json
{
  "Name": "subtitulos",
  "User": "10001:988",
  "Binds": [
    "/srv/cineclub/videos:/videos:ro",
    "/srv/cineclub/listos:/listos",
    "/var/run/docker.sock:/var/run/docker.sock:ro"
  ],
  "NetworkMode": "none",
  "Privileged": false,
  "CapAdd": [],
  "CapDrop": ["ALL"],
  "SecurityOpt": ["no-new-privileges"],
  "ReadonlyRootfs": true,
  "Tmpfs": {},
  "Memory": 536870912,
  "PidsLimit": 50
}
```

La comprobación de la clase da `socket`, y nada más.

> **Notas sobre la configuración**
>
> 1. El programa no corre como root adentro del contenedor, aunque la configuración nombre el socket.
> 2. El filtro de llamadas al sistema está puesto, aunque ningún campo lo diga.
> 3. Los videos están montados con `:ro`, así que «subtitulos» no tiene forma de cambiarlos.
> 4. El socket también está con `:ro`: puede ver los contenedores, y no crear ni borrar ninguno.
> 5. `NetworkMode` en `none` no le impide hablar con Docker, porque el socket le llega como un montaje.
> 6. Sin ninguna capability, una falla del kernel ya no le sirve a este programa para salir.
> 7. Si falla y pide memoria sin parar, el tope evita que se lleve toda la de la máquina.
> 8. Sacar el socket corta F2: antes hay que buscar otra forma de avisarle a «reproductor».
> 9. Que la comprobación dé un solo hallazgo no dice nada sobre lo que el programa hace con los videos que lee.

Para cada una que marques como equivocada, escribí **el dato que la refuta** (una línea de la ficha, un campo o una idea de la clase) y **la prueba mínima** que lo mostraría en una máquina de prueba. Para las otras, escribí qué las sostiene. No hace falta correr nada.
