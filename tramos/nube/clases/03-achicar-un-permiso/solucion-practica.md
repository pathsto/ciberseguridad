# Solución: dos permisos, dos tablas

Tus nombres y tu cantidad de filas pueden ser otros. Lo que se compara es qué se permite, qué se rechaza y qué línea de la ficha lo decide. Las salidas son de una corrida real, con Python 3.14.4 en Linux, el 27 de diciembre de 2026.

## 1. La política de hoy

Permite cualquier acción de almacenamiento sobre cualquier depósito y cualquier archivo: también borrar, cambiar permisos y leer los préstamos.

```text
bien   guardar la copia de una noche: permitido · TodoElAlmacenamiento
FALLA  leer los préstamos de noviembre: permitido (esperaba rechazado) · TodoElAlmacenamiento
2 filas, 1 con falla
```

La fila que falla no es un error de la tabla: muestra el permiso de más.

## 2. Las lecturas

1. Qué acciones se pueden hacer, sobre qué recursos y con qué condiciones.
2. No. Dice que se puede empezar con permisos amplios mientras se averigua qué hace falta, y después trabajar para reducirlos.
3. Sigue de largo. El asterisco reemplaza también las barras.
4. La barra antes de `test`. El patrón es `/*/test/*`, y en `1-test/` hay un guion en ese lugar.

## 3. La tabla

```text
61 pedidos, del 2026-11-01 al 2026-11-30
  30  s3:PutObject     red-calafate-interno/copias/  (2026-11-01 a 2026-11-30)
  30  s3:ListBucket    red-calafate-interno, prefijo copias/  (2026-11-01 a 2026-11-30)
   1  s3:DeleteObject  red-calafate-interno/copias/  (2026-11-12)
```

**Las dos diferencias:**

- **Bajar copias (`s3:GetObject`) no figura, y va.** C3 dice que el programa las baja para restaurar. En noviembre no hizo falta. Con el conteo se habría sacado, y la falla aparecería el día que se dañe la base.
- **Borrar (`s3:DeleteObject`) figura una vez, y no va.** C4 dice que no borra, y los cambios explican ese pedido: fue un error de la 1.4. Con el conteo se habría dejado el permiso que permitió perder una copia.

Un cero y un uno se deciden igual: con la ficha.

Una tabla posible, en `tabla-copias.json`:

```json
[
  {"pedido": "guardar la copia de una noche", "accion": "s3:PutObject", "recurso": "arn:aws:s3:::red-calafate-interno/copias/base-2026-12-01.dump", "espero": "permitido", "porque": "C1"},
  {"pedido": "guardar una copia del año que viene", "accion": "s3:PutObject", "recurso": "arn:aws:s3:::red-calafate-interno/copias/base-2027-01-04.dump", "espero": "permitido", "porque": "C1"},
  {"pedido": "listar las copias", "accion": "s3:ListBucket", "recurso": "arn:aws:s3:::red-calafate-interno", "datos": {"s3:prefix": "copias/"}, "espero": "permitido", "porque": "C2"},
  {"pedido": "bajar una copia para restaurar", "accion": "s3:GetObject", "recurso": "arn:aws:s3:::red-calafate-interno/copias/base-2026-11-03.dump", "espero": "permitido", "porque": "C3"},
  {"pedido": "borrar una copia", "accion": "s3:DeleteObject", "recurso": "arn:aws:s3:::red-calafate-interno/copias/base-2026-11-03.dump", "espero": "rechazado", "porque": "C4"},
  {"pedido": "cambiar quién puede ver una copia", "accion": "s3:PutObjectAcl", "recurso": "arn:aws:s3:::red-calafate-interno/copias/base-2026-11-03.dump", "espero": "rechazado", "porque": "C5"},
  {"pedido": "leer los préstamos de noviembre", "accion": "s3:GetObject", "recurso": "arn:aws:s3:::red-calafate-interno/prestamos/2026-11.csv", "espero": "rechazado", "porque": "C5"},
  {"pedido": "leer el documento de una socia", "accion": "s3:GetObject", "recurso": "arn:aws:s3:::red-calafate-interno/copias-documentos/socia-0412.pdf", "espero": "rechazado", "porque": "C5"},
  {"pedido": "pisar un archivo del catálogo", "accion": "s3:PutObject", "recurso": "arn:aws:s3:::red-calafate-catalogo/publicado/libros.json", "espero": "rechazado", "porque": "C5"},
  {"pedido": "listar el depósito entero", "accion": "s3:ListBucket", "recurso": "arn:aws:s3:::red-calafate-interno", "espero": "rechazado", "porque": "C5"},
  {"pedido": "listar los préstamos", "accion": "s3:ListBucket", "recurso": "arn:aws:s3:::red-calafate-interno", "datos": {"s3:prefix": "prestamos/"}, "espero": "rechazado", "porque": "C5"}
]
```

**Queda abierto:** el permiso de guardar alcanza para pisar una copia buena con una mala. Se cubre con otra defensa, como que el almacenamiento conserve versiones, y no con estas reglas.

## 4. La política nueva

En `copias.json`:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "GuardarYRestaurar",
      "Effect": "Allow",
      "Action": ["s3:PutObject", "s3:GetObject"],
      "Resource": "arn:aws:s3:::red-calafate-interno/copias/*"
    },
    {
      "Sid": "ListarCopias",
      "Effect": "Allow",
      "Action": "s3:ListBucket",
      "Resource": "arn:aws:s3:::red-calafate-interno",
      "Condition": { "StringEquals": { "s3:prefix": "copias/" } }
    }
  ]
}
```

`"Version": "2012-10-17"` es la versión del formato, no la fecha de tu política. Ya venía escrita.

```text
bien   guardar la copia de una noche: permitido · GuardarYRestaurar
bien   guardar una copia del año que viene: permitido · GuardarYRestaurar
bien   listar las copias: permitido · ListarCopias
bien   bajar una copia para restaurar: permitido · GuardarYRestaurar
bien   borrar una copia: no hay permiso · ninguna regla lo permite
bien   cambiar quién puede ver una copia: no hay permiso · ninguna regla lo permite
bien   leer los préstamos de noviembre: no hay permiso · ninguna regla lo permite
bien   leer el documento de una socia: no hay permiso · ninguna regla lo permite
bien   pisar un archivo del catálogo: no hay permiso · ninguna regla lo permite
bien   listar el depósito entero: no hay permiso · ninguna regla lo permite
bien   listar los préstamos: no hay permiso · ninguna regla lo permite
11 filas, 0 con falla
```

**También valen:**

- Un recurso más ajustado, como `copias/base-*` o `copias/base-*.dump`: los nombres de C1 empiezan y terminan así. `copias/base-2026-*` no vale: deja de andar en enero.
- `StringLike` con `copias/*`. Deja pedir también una parte de la lista, como `copias/base-2026-11`, que muestra nombres que ya se pueden ver. `copias*`, sin la barra, muestra los de `copias-documentos/`.
- Una regla por acción, o sumar reglas `Deny`. Un `Deny` puede ser útil si mañana otra política da permiso de más. Acá no hace falta para pasar la tabla.

**No vale** una sola regla con las tres acciones y la condición: guardar y bajar no traen `s3:prefix`, y se rechazarían.

## 5. Las aberturas

**La política por conteo** falla en dos filas, una de cada lado:

```text
FALLA  bajar una copia para restaurar: no hay permiso (esperaba permitido) · ninguna regla lo permite
FALLA  borrar una copia: permitido (esperaba rechazado) · LoQueUso
11 filas, 2 con falla
```

Esa noche no se nota ninguna: guardar y listar andan. La de restaurar aparece cuando se dañe la base. La de borrar puede no aparecer nunca, o aparecer con otra versión que borre. Por eso «anoche anduvo» no alcanza.

**Tu política, abierta de a un cambio**, con esta tabla:

| Cambio | Filas que fallan |
| --- | --- |
| **a.** `s3:*` | borrar una copia; cambiar quién puede ver una copia |
| **b.** Todo el almacenamiento | leer los préstamos; leer el documento de una socia; pisar un archivo del catálogo |
| **c.** `copias*` | leer el documento de una socia |
| **d.** Sin condición | listar el depósito entero; listar los préstamos |

**La política anterior** falla en siete filas, todas de «rechazado». Las cuatro de «permitido» dan bien: solas, no habrían notado nada.

**La única en notar una abertura**, en esta tabla, es «leer el documento de una socia», con la **c**. En la tuya puede haber otras: si no pusiste la fila de cambiar permisos, «borrar una copia» es la única que nota la **a**. La del documento se parece a «leer los préstamos», y prueba otra cosa: la barra. Si alguien la borra, `copias*` pasa toda la tabla. Conviene que el nombre de la fila lo diga.

**Qué muestra y qué no.** Muestra que la tabla nota esos cuatro cambios. No muestra que note cualquier otro, ni que el proveedor decida igual con otras políticas en juego.

## 6. El agente

**La frase.** «Solo lectura» no dice **qué** se lee. Con esa política, el agente puede leer `prestamos/2026-11.csv`, con lo que se llevó cada persona, y ponerlo en una respuesta al público.

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "LeerLoPublicado",
      "Effect": "Allow",
      "Action": "s3:GetObject",
      "Resource": "arn:aws:s3:::red-calafate-catalogo/publicado/*"
    }
  ]
}
```

**No lleva condición:** no pide listas, y la acción con el recurso ya dejan afuera todo lo demás. Nombrar solo `libros.json` y `horarios.json` no cumple A1, porque se van a sumar archivos.

La política anterior, con una tabla posible:

```text
bien   leer los libros publicados: permitido · SoloLectura
bien   leer un archivo que se sume: permitido · SoloLectura
FALLA  leer los préstamos de noviembre: permitido (esperaba rechazado) · SoloLectura
FALLA  leer una ficha sin revisar: permitido (esperaba rechazado) · SoloLectura
bien   cambiar lo publicado: no hay permiso · ninguna regla lo permite
FALLA  listar el depósito interno: permitido (esperaba rechazado) · SoloLectura
6 filas, 3 con falla
```

Con la nueva, las seis dan bien. «Cambiar lo publicado» ya se rechazaba antes, y la fila igual hace falta: es la que nota un `s3:*` sobre `publicado/`.

Si el modelo recibe un pedido raro del público, esta política no evita que lo intente. Evita que el almacenamiento le entregue un préstamo a su identidad.

## 7. La radio

**La propuesta acierta** en dejar de permitir todo y en guardar en `programas/` (R1). **Se equivoca dos veces:**

- **Leer `socios/correos.csv` no va**, aunque se use todas las noches. R4: el boletín no sale más y el programa no usa lo que lee. Sacarlo no corta nada, porque si falla lo anota y sigue.
- **Bajar de `programas/` y guardar en `resumenes/` van**, aunque no figuren. R2 los pide en enero, y el registro es de octubre.

En «copias», lo que sobraba se había usado una vez. Acá se usa 31. La cantidad no decide en ninguno de los dos casos.

| Pedido | Espero | Por qué |
| --- | --- | --- |
| Guardar `programas/2026-12-28.mp3` | permitido | R1 |
| Bajar `programas/2026-03-02.mp3` | permitido | R2 |
| Guardar `resumenes/2026.mp3` | permitido | R2 |
| Leer `socios/correos.csv` | rechazado | R4 |
| Borrar `programas/2026-03-02.mp3` | rechazado | R3 |
| Listar el depósito | rechazado | R3 |
| Bajar `resumenes/2025.mp3` | rechazado | R2: los guarda, no los baja |

**La política**, en palabras: permitir `s3:PutObject` sobre `radio-audios/programas/*` y `radio-audios/resumenes/*`; permitir `s3:GetObject` sobre `radio-audios/programas/*`. Sin condición: no pide listas.

**Una abertura:** en enero algo falla y alguien pone `radio-audios/*` en el recurso de bajar. La nota la fila de `socios/correos.csv`.

**Antes de enero:** correr a mano la tarea del resumen con unos pocos programas y un nombre de prueba en `resumenes/`. Al día siguiente del cambio, mirar que el programa de la noche esté guardado y que aparezca el rechazo de `socios/correos.csv`, que es lo esperado. No queda probado el resumen con el año entero, ni que la ficha esté completa.

Tu respuesta también vale si primero se corrige el programa para que no lea a los socios, siempre que el permiso se saque. Esperar a la corrección para sacarlo es más prudente de lo necesario: R4 dice que el programa sigue.

> **Fuentes**, en inglés y solo enlazadas, de Amazon Web Services: [Security best practices in IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html), [Resource](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_resource.html), [Condition operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html) y [PutObject](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutObject.html). Los casos y las políticas son propios.
