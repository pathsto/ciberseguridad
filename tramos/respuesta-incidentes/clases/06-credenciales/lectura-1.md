# Hasta dónde llega (8 min)

Alguien entró a un equipo. Ahí había claves guardadas, sesiones abiertas y contraseñas en el navegador. Todo eso son **credenciales** (*credentials*): lo que un sistema acepta como prueba de que sos vos, o de que un programa tiene permiso.

La pregunta de hoy no es cuáles se usaron. Es **cuáles pudo leer**.

## Expuesta no quiere decir usada

Una credencial está **expuesta** (*exposed*) si quien entró la pudo leer. Copiar una clave lleva un segundo y muchas veces no queda anotado. Que ningún registro muestre un uso raro dice que no se vio nada, no que nadie la tenga.

La guía de PagerDuty, una empresa que atiende avisos de fallas, lo dice sin vueltas: las contraseñas y claves guardadas en el equipo tocado se dan por comprometidas, sin importar cómo estuvieran guardadas.

## Una lleva a otra

Con cada credencial expuesta se hacen dos preguntas:

1. **¿Qué abre?**
2. **¿Qué otras credenciales se leen desde ahí?**

Las que aparecen en la segunda también quedan expuestas, y con ellas se vuelve a preguntar. Se termina cuando no aparece ninguna nueva. Eso es su **alcance** (*reach*).

## Un caso resuelto

**Caso ficticio.** En una escuela de música entraron a la computadora `recepcion`. Yanina tiene esta tabla:

| Credencial | Qué abre | Desde dónde se lee |
| --- | --- | --- |
| `ssh-taller` | El servidor `aulas`, con la cuenta `taller` | `recepcion` |
| `contrasena-caja` | El programa de cuotas | `recepcion` |
| `token-avisos` | El envío de mensajes a las familias | `aulas`, con la cuenta `taller` |
| `clave-alumnos` | La base de alumnos | `aulas`, solo con la cuenta `root` |
| `contrasena-yanina` | El programa de cuotas | La libreta de Yanina |

Un **token** es una clave larga que usa un programa para identificarse, sin que nadie la escriba. `root` es la cuenta que puede todo en un Linux.

Yanina dibuja el recorrido:

```text
recepcion ──┬── ssh-taller ── aulas, como taller ── token-avisos ── mensajes
            └── contrasena-caja ── programa de cuotas
```

Y lo lee renglón por renglón:

- **En `recepcion` había dos.** Expuestas.
- **`ssh-taller` abre `aulas`,** y ahí la cuenta `taller` puede leer `token-avisos`. Expuesta también, aunque nunca estuvo en `recepcion`.
- **`clave-alumnos` está en el mismo servidor, y no se llega.** La lee solo `root`, y la cuenta `taller` no puede convertirse en `root`. Lo que cuenta es con qué cuenta se entra, no el nombre del equipo.
- **`contrasena-yanina` está en papel.** No se llega.

Son tres expuestas. Las otras dos no se tocan, y Yanina anota por qué. Si más tarde aparece que `taller` podía usar `sudo`, que da permisos de `root`, la cuenta se hace de nuevo.

## Borrarla no la anula

Alguien propone borrar `ssh-taller` de `recepcion`. No alcanza: quien la copió la sigue teniendo, y `aulas` la sigue aceptando. **La que decide si una clave sirve es la puerta, no el archivo donde estaba.**

Con Git, además, ni siquiera se borra. Git guarda todas las versiones de un proyecto. En este ejemplo, una clave inventada se sacó del archivo en el segundo cambio:

```sh
git log --oneline -S 'CLAVE-DE-EJEMPLO-4471'
git show HEAD~1:avisos.conf
```

`git log` lista los cambios; `--oneline` muestra uno por renglón, y `-S` deja solo los que agregaron o sacaron ese texto. `git show` muestra un archivo como estaba: `HEAD~1` es el cambio anterior al último. La salida:

```text
2a3ef2c Sacar la clave del archivo
ea71e1e Agregar los avisos
destino = avisos.example
clave = CLAVE-DE-EJEMPLO-4471
```

El archivo de hoy ya no la tiene, y la clave sigue ahí. Lo que la desactiva es **anularla** (*revoke*): que la puerta deje de aceptarla.

Antes del chequeo, tapá el dibujo y decí por qué `token-avisos` está expuesta y `clave-alumnos` no.

> **Fuente:** que lo guardado en el equipo se da por comprometido, de «Assess Risk» en [Security Incident Response](https://github.com/PagerDuty/incident-response-docs/blob/master/docs/during/security_incident_response.md), de PagerDuty, [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0). Que sacar un secreto del código no alcanza y hay que anularlo, de [Remediating a leaked secret in your repository](https://docs.github.com/en/code-security/tutorials/remediate-leaked-secrets/remediating-a-leaked-secret), de GitHub, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: paráfrasis en español. La escuela es propia. La salida de Git sale de un repositorio de prueba, con Git 2.53.0; los números de cada cambio van a ser otros en el tuyo.
