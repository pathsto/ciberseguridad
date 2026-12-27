# Solución: el informe de la curtiembre

Las equivocadas son la **3**, la **6** y la **8**.

## Las tres equivocadas

**3. La imagen sí trae la clave de envíos.** Está en la configuración, en `CLAVE_ENVIOS`. La búsqueda en las capas está bien hecha, y le falta la otra mitad. **Bien escrita:** «La clave de envíos no está en los archivos de las capas; está en la configuración, y la lee cualquiera que tenga la imagen». **Qué hacía falta:** acordarse de que una imagen no es solo sus capas. **Prueba mínima:** `python3 imagen.py buscar curtiembre inventada-envios-P5Z2JB`:

```text
en la configuración: config.Env[1]
en la configuración: history[4].created_by
```

**6. Otra capa no saca nada.** La clave del banco está en la capa 2. Una capa que borre `banco.conf` agrega una marca arriba, y la 2 sigue igual. Además dejaría al programa sin su configuración. **Bien escrita:** «Hay que volver a armar la imagen sin copiar nunca el `banco.conf` que tiene la clave». **Qué hacía falta:** separar lo que se ve de lo que está. **Prueba mínima:** la capa 3 ya reemplazó ese archivo, y con `python3 imagen.py buscar curtiembre inventada-banco-H3N6WD` la clave sigue apareciendo:

```text
en la capa 2: srv/pedidos/banco.conf
```

**8. Una etiqueta se puede mover, tenga o no un número.** Quien publica puede hacer que `pedidos:3` lleve a otra imagen; de hecho, si la curtiembre corrige esta y conserva el nombre, eso es lo que va a pasar. **Bien escrita:** «Para recibir siempre esta misma imagen, hay que pedirla por su digest». **Qué hacía falta:** distinguir un nombre que alguien elige de uno que sale del contenido. **Prueba mínima:** la tabla de la lectura 2, y lo que viste en la parte 5: `calafate` y `corregida` tienen la misma etiqueta y otro manifiesto.

## Las que se sostienen

- **1:** la marca de la capa 3 tapa `cuero-a.txt` y `cuero-b.txt`. `cuero-c.txt` llega después, en la 4.
- **2:** la marca nombra `muestras`, y `muestras-viejas.txt` es otro nombre.
- **4:** se ve el de la capa 3. Es cierto, y no contradice lo que falla en la 6.
- **5:** la capa 4 lo tapa y la 1 lo conserva. No era una clave, pero nombra a una persona: borrar tampoco saca datos personales.
- **7:** dice justo lo que muestra la cuenta. No dice que el manifiesto sea el que se publicó, ni que el contenido esté bien.
- **9:** los dos talleres ya tienen la clave del banco y la de envíos. Una imagen nueva no se las saca.

La 3 y la 6 fallan por lo mismo: miran una parte de la imagen y hablan de la imagen entera.
