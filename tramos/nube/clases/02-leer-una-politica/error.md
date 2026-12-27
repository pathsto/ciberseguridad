# El informe del vivero

Caso ficticio. Un vivero guarda fotos y sueldos en la nube, en una sola cuenta. Le pidieron a un asistente un informe de quién puede qué. El informe está escrito para esta clase: es ordenado y suena seguro. **Tres de las nueve afirmaciones están equivocadas:** las políticas las contradicen.

Estas son **todas** las políticas de la cuenta. Hay tres depósitos: `vivero-ejemplo-fotos`, `vivero-ejemplo-fotos-familia` y `vivero-ejemplo-sueldos`.

**`identidad-pagina`**, puesta en `role/pagina`:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "LeerFotos",
      "Effect": "Allow",
      "Action": "s3:GetObject",
      "Resource": "arn:aws:s3:::vivero-ejemplo-fotos*"
    },
    {
      "Sid": "NoBorradores",
      "Effect": "Deny",
      "Action": "s3:GetObject",
      "Resource": "arn:aws:s3:::vivero-ejemplo-fotos/*",
      "Condition": {
        "StringEquals": { "s3:ExistingObjectTag/estado": "borrador" }
      }
    }
  ]
}
```

**`deposito-fotos`**, puesta en `vivero-ejemplo-fotos`:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "BrunoSube",
      "Effect": "Allow",
      "Principal": { "AWS": "arn:aws:iam::111122223333:user/bruno" },
      "Action": "s3:PutObject",
      "Resource": "arn:aws:s3:::vivero-ejemplo-fotos/*"
    }
  ]
}
```

**`deposito-sueldos`**, puesta en `vivero-ejemplo-sueldos`:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "SoloAdela",
      "Effect": "Allow",
      "Principal": { "AWS": "arn:aws:iam::111122223333:user/adela" },
      "Action": [
        "s3:GetObject",
        "s3:PutObject"
      ],
      "Resource": "arn:aws:s3:::vivero-ejemplo-sueldos/*"
    },
    {
      "Sid": "LaPaginaNo",
      "Effect": "Deny",
      "Principal": { "AWS": "arn:aws:iam::111122223333:role/pagina" },
      "Action": "s3:*",
      "Resource": [
        "arn:aws:s3:::vivero-ejemplo-sueldos",
        "arn:aws:s3:::vivero-ejemplo-sueldos/*"
      ]
    }
  ]
}
```

«Hoy» es con estas políticas. «Mañana» es lo mismo, más una línea nueva en la política de esa identidad.

> **Informe**
>
> 1. La página puede leer una foto de `vivero-ejemplo-fotos` con la etiqueta `estado` en `publicada`.
> 2. Una foto de `vivero-ejemplo-fotos` sin etiqueta, la página no la puede leer.
> 3. La página también puede leer `vivero-ejemplo-fotos-familia/cumple.jpg`.
> 4. Adela puede leer los sueldos, aunque ninguna política esté puesta en su usuario.
> 5. Bruno puede volver a bajar las fotos que él mismo subió a `vivero-ejemplo-fotos`.
> 6. Adela no puede borrar un archivo de sueldos.
> 7. Si mañana le suman a la página un `Allow` para leer los sueldos, los va a poder leer.
> 8. Si mañana le suman a Bruno un `Allow` para leer los sueldos, los va a poder leer.
> 9. Si hoy se borrara `LaPaginaNo`, la página seguiría sin poder leer los sueldos.

Para cada afirmación que marques, escribí **la línea que la refuta**, o la que falta, **por qué**, y **cómo la escribirías bien**. Para las otras, qué las sostiene.

Decidí primero en papel. Después, si hiciste la práctica, buscá **la prueba mínima** de cada error con tu evaluador. Por ejemplo, para la 1:

```sh
python3 evaluar.py pedir vivero role/pagina s3:GetObject \
  vivero-ejemplo-fotos/rosal.jpg s3:ExistingObjectTag/estado=publicada
```

Sin el último dato, el objeto no tiene etiqueta. Con `--con-permiso` al final, es «mañana». Para la 9 hace falta cambiar un archivo: alcanza con el papel.
