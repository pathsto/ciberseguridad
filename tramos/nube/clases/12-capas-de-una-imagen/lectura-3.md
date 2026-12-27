# De qué paso sale cada cosa (8 min)

Casi nadie escribe capas a mano. Se escribe un **Dockerfile**: una lista de instrucciones para armar la imagen. Para saber dónde puede quedar una clave, hay que saber qué deja cada una.

| Instrucción | Qué hace | Dónde deja algo |
| --- | --- | --- |
| `FROM` | Elige la imagen de la que se parte | Sus capas y su configuración |
| `COPY` | Copia archivos de tu carpeta | Una capa |
| `RUN` | Corre un programa mientras se arma | Una capa con lo que cambió, y la orden en la historia |
| `ARG` | Recibe un dato al armar, con `--build-arg` | La historia, en la configuración |
| `ENV` | Define una variable que el programa va a ver | La configuración |
| `CMD` | Dice qué arranca | La configuración |

La **historia** (*history*) es la parte de la configuración que anota cómo se armó cada paso. `docker history` la muestra.

## Un caso resuelto: tres maneras de usar una clave

**Caso ficticio.** Un luthier baja una lista de maderas con una clave, mientras se arma la imagen.

**Con `ARG`.** El valor no está cuando el contenedor corre, y por eso parece seguro. Pero queda escrito en la historia. La documentación de Docker avisa que no se use para claves.

**Copiarla y borrarla después.** `COPY` cierra una capa con la clave. El `RUN rm` siguiente agrega otra, con la marca.

**Montarla.** Un *secret mount* pone la clave en un archivo **solo mientras dura ese `RUN`**:

```sh
RUN --mount=type=secret,id=maderas bajar-lista --clave-en /run/secrets/maderas
```

Al armar se le dice de dónde sacarla, con `docker build --secret id=maderas,src=maderas.clave .` La clave no pasa por `COPY`, y el archivo montado no entra en la capa. La historia guarda la orden, que nombra el archivo y no lo que dice.

Montar no hace magia. Si el programa copia la clave a otro archivo, o la escribe en lo que genera, ese archivo **sí** queda en la capa. Por eso se vuelve a buscar.

## Dos lugares donde buscar

Una búsqueda completa mira **todas las capas**, no solo lo que se ve al final, y **la configuración**: variables e historia. Y encuentra lo que se le pide. Una clave comprimida o escrita de otra forma no aparece con una búsqueda de texto. La frase que se sostiene es «busqué este texto en las capas y en la configuración, y no está».

## Si la imagen ya salió

Rehacer la imagen arregla la próxima. Quien bajó la anterior la conserva, y borrar la etiqueta no se la saca. Tampoco sabés si alguien la abrió. Entonces:

1. **Retirar la clave** donde se usa, para que deje de servir. Es lo que corta el problema.
2. Crear otra, y armar la imagen sin que quede adentro.
3. Publicarla, avisar a quien usa la anterior y borrar la vieja de donde se publica.
4. Mirar el registro de uso de la clave, desde el día en que salió la imagen.

A veces retirarla antes de tener la nueva corta un trabajo que no puede parar. Ahí se crea la otra primero y se retira la vieja apenas se cambió. Se decide con el caso. Lo que no cambia es que hay que retirarla.

## Un caso para decidir

El mismo luthier encontró, en la imagen que publicó hace un mes, la clave en `ENV`. Propone borrar la etiqueta y publicar otra imagen sin esa línea. Anotá qué resuelve eso, qué queda abierto y por dónde empezarías. El chequeo pregunta por casos parecidos.

## Para llevarte

- Una imagen es una pila de tar y dos JSON. Se abre sin arrancar nada.
- Borrar en una capa tapa; no saca.
- Una etiqueta se puede mover. Un digest nombra un contenido, y no dice si es bueno.
- Una clave puede quedar en una capa o en la configuración. Hay que buscar en las dos.
- Si la imagen ya salió, la clave se retira.

> **Fuentes:** los montajes de secretos, y que los argumentos y las variables quedan en la imagen, de [Build secrets](https://docs.docker.com/build/building/secrets/); qué muestra `docker history` y la advertencia sobre `ARG`, de «ARG» en [Dockerfile reference](https://docs.docker.com/reference/dockerfile/), de Docker, en inglés, solo enlazadas y con palabras propias. La historia y las variables, de [Image Configuration](https://github.com/opencontainers/image-spec/blob/v1.1.1/config.md), de la Open Container Initiative, en inglés, [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0). Retirar enseguida una clave expuesta y crear otra, adaptado de «Remediation» en [Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html), de OWASP, en inglés, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: traducción, resumen y orden propio. El luthier y sus programas son inventados.
