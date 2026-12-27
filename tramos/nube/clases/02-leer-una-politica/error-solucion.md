# Solución: el informe del vivero

Las equivocadas son la **2**, la **5** y la **7**.

## Las tres equivocadas

**2. Una foto sin etiqueta se puede leer.** `LeerFotos` coincide. `NoBorradores` prohíbe si `estado` es **igual** a `borrador`, y sin etiqueta esa condición no se cumple. **Bien escrita:** «La página puede leer las fotos sin etiqueta: solo se frenan las marcadas como borrador». **Qué hacía falta:** preguntar qué da la condición cuando el dato no viene.

```sh
python3 evaluar.py pedir vivero role/pagina s3:GetObject \
  vivero-ejemplo-fotos/rosal.jpg
```

```text
permitido: LeerFotos
```

**5. Bruno sube y no baja.** `BrunoSube` permite solo `s3:PutObject`, y ninguna otra línea lo nombra. Haber subido un archivo no da permiso para leerlo. **Bien escrita:** «Bruno puede guardar fotos en `vivero-ejemplo-fotos`, y no puede leerlas». **Qué hacía falta:** leer la acción, además del nombre y el depósito.

```sh
python3 evaluar.py pedir vivero user/bruno s3:GetObject \
  vivero-ejemplo-fotos/rosal.jpg
```

```text
no hay permiso: ninguna línea
```

**7. La página seguiría sin poder.** `LaPaginaNo` es un `Deny` que la nombra, y gana aunque le sumen un `Allow`. **Bien escrita:** «Aunque mañana le sumen a la página un `Allow` para leer los sueldos, `LaPaginaNo` lo sigue prohibiendo». **Qué hacía falta:** distinguir «está prohibido» de «no hay permiso».

```sh
python3 evaluar.py pedir vivero role/pagina s3:GetObject \
  vivero-ejemplo-sueldos/2027-02.csv --con-permiso
```

```text
está prohibido: LaPaginaNo
```

## Las que se sostienen

- **1** se parece a la 2. `LeerFotos` coincide, y `publicada` no es igual a `borrador`.
- **3:** `LeerFotos` termina en `fotos*`, sin barra, y `vivero-ejemplo-fotos-familia` empieza igual. `NoBorradores` habla solo de `vivero-ejemplo-fotos/`. Seguramente nadie quería esto, pero la afirmación dice lo que las políticas permiten.
- **4:** el `Allow` de `SoloAdela` está en el depósito, y con uno alcanza.
- **6:** `SoloAdela` permite leer y guardar. Borrar no está. Ojo: guardar deja pisar un archivo con otro del mismo nombre. No es borrarlo, y para los datos puede ser igual de malo.
- **8** se parece a la 7, y es correcta. A Bruno hoy le falta permiso, y ningún `Deny` lo alcanza.
- **9:** sin `LaPaginaNo` tampoco hay un `Allow`: `LeerFotos` no llega a los sueldos. Se seguiría rechazando, pero el rechazo sería más débil: un `Allow` nuevo lo abriría.

La 7 y la 9 juntas explican para qué sirve un `Deny` que hoy parece de más.
