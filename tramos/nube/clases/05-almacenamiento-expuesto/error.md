# El informe de la radio

Caso ficticio. Una radio comunitaria guarda archivos en la nube. Le pidieron a un asistente un informe de qué le llega a alguien de afuera. El informe está escrito para esta clase: es ordenado y suena seguro. **Tres de las nueve afirmaciones están equivocadas:** las reglas de la radio o las de la clase las contradicen.

La radio tiene dos cuentas del mismo proveedor: **sitio**, con el bloqueo general **apagado**, y **archivo**, con el bloqueo **prendido**. Estas son **todas** las reglas de cada depósito. Todas las líneas son sobre leer (`s3:GetObject`) cualquier archivo del depósito.

| Depósito y cuenta | Archivo y etiquetas | Política | Lista de acceso del archivo |
| --- | --- | --- | --- |
| `radio-ejemplo-programas`, sitio | `2027/03-01.mp3`, `estado` en `emitido` | `LoEmitido`: `Allow`, `"*"`, si `estado` es igual a `emitido` (`StringEquals`) | Solo la propia cuenta |
| `radio-ejemplo-notas`, sitio | `entrevista.mp3`, sin etiqueta | `Edicion`: `Allow`, `role/edicion` | La propia cuenta, y `READ` para `AuthenticatedUsers` |
| `radio-ejemplo-musica`, sitio | `cesiones.pdf`, sin etiqueta | `Escuchar`: `Allow`, `"*"`. `SoloLibre`: `Deny`, `"*"`, si `tipo` es distinto de `libre` (`StringNotEquals`) | Solo la propia cuenta |
| `radio-ejemplo-oyentes`, archivo | `telefonos.csv`, sin etiqueta | `Edicion`: `Allow`, `role/edicion` | La propia cuenta, y `READ` para `AllUsers` |
| `radio-ejemplo-facturas`, archivo | `2027-02.pdf`, sin etiqueta | `Edicion`: `Allow`, `role/edicion` | Solo la propia cuenta |

> **Informe**
>
> 1. El programa del 1 de marzo lo puede abrir cualquiera, con cuenta o sin ella, porque tiene la etiqueta que la línea pide.
> 2. A `cesiones.pdf` hoy no llega nadie de afuera: una línea lo permite y otra lo prohíbe.
> 3. Fuera de la radio, nadie puede abrir `entrevista.mp3`, porque la lista pide identificarse.
> 4. Si apagan el bloqueo de la cuenta archivo, `telefonos.csv` y `2027-02.pdf` quedan abiertos.
> 5. Si mañana suben a `radio-ejemplo-programas` un programa sin etiqueta y con la lista solo para la propia cuenta, no le va a llegar a nadie de afuera.
> 6. Hoy `telefonos.csv` no le llega a nadie de afuera, aunque su lista de acceso le dé `READ` a `AllUsers`.
> 7. Si a `cesiones.pdf` le ponen la etiqueta `tipo` en `libre`, lo va a poder abrir cualquiera.
> 8. Un enlace firmado y vigente a `2027-02.pdf`, hecho por alguien de edición, no le sirve a una oyente sin cuenta: lo frena el bloqueo.
> 9. Que el servicio cifre `telefonos.csv` en el disco, con sus propias claves, no cambia a quién le llega.

Para cada afirmación que marques, escribí **la regla que la refuta**, **por qué**, y **cómo la escribirías bien**. Para las otras, qué las sostiene.

Decidí primero en papel. Después, si hiciste la práctica, buscá **la prueba mínima** de cada error que se pueda probar con tu programa. Los depósitos están en la carpeta `radio/`. Por ejemplo, para la 1:

```sh
python3 evaluar.py mirar radio radio-ejemplo-programas
```

Con `--sin-bloqueo`, contesta como si estuviera apagado. Con `--sin-etiqueta` o `--etiqueta tipo=libre`, como si el archivo tuviera esas etiquetas.
