# Solución: el informe de la radio

Las equivocadas son la **3**, la **4** y la **8**.

## Las tres equivocadas

**3. `entrevista.mp3` le llega a cualquiera que tenga una cuenta del proveedor.** `AuthenticatedUsers` no es la gente de la radio: es toda persona con una cuenta de AWS, y el bloqueo de esa cuenta está apagado. **Bien escrita:** «A `entrevista.mp3` llega cualquiera con una cuenta del proveedor, sea o no de la radio». **Qué hacía falta:** preguntar *ante quién* hay que identificarse.

```sh
python3 evaluar.py mirar radio radio-ejemplo-notas
```

```text
cualquiera con cuenta: lista
```

**4. Se abre uno solo de los dos.** A `telefonos.csv` lo abre su lista, y hoy lo tapa el bloqueo. A `2027-02.pdf` no lo abre nada: con el bloqueo o sin él, está cerrado. **Bien escrita:** «Si apagan el bloqueo, queda abierto `telefonos.csv`; `2027-02.pdf` sigue cerrado». **Qué hacía falta:** separar «está tapado» de «no hay nada que tapar».

```sh
python3 evaluar.py mirar radio radio-ejemplo-facturas --sin-bloqueo
```

```text
nadie de afuera: ninguna regla lo abre
```

**8. El enlace sirve.** Un enlace firmado es un pedido con el permiso de quien firmó, y `role/edicion` puede leer ese archivo. El bloqueo frena lo que está abierto al público, y este archivo no lo está. **Bien escrita:** «Un enlace firmado y vigente le sirve a quien lo tenga, con el bloqueo prendido o apagado». **Qué hacía falta:** recordar qué mira el servicio al abrir un enlace. Tu programa no lo prueba, porque no mira el bloqueo. Lo sostiene la página de Google: los enlaces firmados «are not affected by public access prevention».

## Las que se sostienen

- **1:** `LoEmitido` coincide, la etiqueta es igual y el bloqueo del sitio está apagado.
- **2:** `Escuchar` coincide. `SoloLibre` también, porque sin etiqueta «distinto de `libre`» se cumple, y un `Deny` gana.
- **5:** sin etiqueta, «igual a `emitido`» no se cumple. La lista tampoco lo abre.
- **6** se parece a la 4. La lista lo abre y el bloqueo de la cuenta archivo lo tapa. Es cierta y es una mala noticia: depende de una sola defensa.
- **7:** con `tipo` en `libre`, `SoloLibre` deja de coincidir y queda `Escuchar`. El mismo archivo cambia de estado sin que nadie toque la política.
- **9** se parece a la 8: las dos hablan de una defensa que parece alcanzar a todo. El servicio tiene la clave y descifra para quien las reglas dejan pasar.

```sh
python3 evaluar.py mirar radio radio-ejemplo-oyentes
python3 evaluar.py mirar radio radio-ejemplo-oyentes --sin-bloqueo
```

```text
nadie de afuera: bloqueo
```

```text
cualquiera: lista
```
