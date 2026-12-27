# Diez pedidos y un evaluador (155 min)

La práctica suma 155 minutos en seis partes. Podés cortar al terminar cualquiera: todo queda en `trabajo/`. El mejor lugar es después de la 3.

**Ayuda permitida: documentación** en las partes 1, 3, 4 y 5: las lecturas, el README del laboratorio, la documentación de Python y las páginas enlazadas. Sirve para buscar cómo se usa algo, no para que te den el resultado. En las partes 2 y 6, **sin ayuda**: solo tus notas y esta consigna. Todo es gratis y sin cuenta. Solo la parte 1 y la descarga usan internet.

Necesitás Python 3.9 o posterior. **Si un paso falla, no sigas con el siguiente:** anotá el comando y el mensaje, y mirá «Si algo falla» en el README.

**Todos los casos son ficticios.** Las políticas son archivos en tu computadora: nada se conecta a AWS. No busques esos depósitos en internet.

## 1. Tres páginas de AWS (25 min)

Están en inglés.

1. En [How AWS enforcement code logic evaluates requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic_policy-eval-denyallow.html), leé el comienzo y el punto «Deny evaluation».
   - ¿Qué es un *implicit deny*? ¿Y un *explicit deny*?
   - ¿Qué pasa si se encuentra un solo *explicit deny* que se aplica?
2. En [Policy evaluation for requests within a single account](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic_policy-eval-basics.html), leé el recuadro «Important» y el ejemplo de Carlos.
   - Carlos guarda un archivo en el depósito que termina en `-logs`. ¿Qué línea decide?
   - Después lo guarda en el otro. ¿Cuántas de las dos políticas lo permiten? ¿Cuántas hacían falta?
   - El `Deny` de Carlos dice `*log*`. ¿Alcanzaría a un depósito llamado `red-calafate-catalogo`?
3. En [Condition operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html), leé el recuadro «Important» del comienzo.
   - Si el pedido no trae la clave, ¿qué da la condición? ¿Y si el operador es negado, como `StringNotLike`?

Copiá la frase corta en la que te apoyás. Si una página no abre, seguí con las otras y las lecturas, y anotá cuál faltó.

**Para retomar:** guardá las respuestas.

## 2. Diez pedidos en papel (30 min)

La **Red de Bibliotecas Populares Calafate**, inventada, guarda archivos en la nube. Celia Brizuela coordina y Nahuel Ortiz se ocupa de los sistemas. Usan una sola cuenta, con cinco identidades: `user/celia`, `user/nahuel` y tres programas. `role/catalogo-web` es la página del catálogo, `role/copias` hace la copia nocturna y `role/asistente-consultas` es un agente que contesta consultas con lo publicado.

Estas son **todas** las políticas de la cuenta. `Resource` y `Principal` van con el nombre completo.

**`identidad-copias`**, puesta en `role/copias`:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "GuardarCopias",
      "Effect": "Allow",
      "Action": [
        "s3:PutObject",
        "s3:GetObject"
      ],
      "Resource": "arn:aws:s3:::red-calafate-copias*"
    }
  ]
}
```

**`identidad-asistente-consultas`**, puesta en `role/asistente-consultas`:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "LeerPublicado",
      "Effect": "Allow",
      "Action": "s3:GetObject",
      "Resource": "arn:aws:s3:::red-calafate-catalogo/*",
      "Condition": {
        "StringEquals": { "s3:ExistingObjectTag/estado": "publicado" }
      }
    },
    {
      "Sid": "ListarFichas",
      "Effect": "Allow",
      "Action": "s3:ListBucket",
      "Resource": "arn:aws:s3:::red-calafate-catalogo",
      "Condition": {
        "StringLike": { "s3:prefix": "fichas/*" }
      }
    }
  ]
}
```

`s3:prefix` es el comienzo del nombre que se pide listar.

**`identidad-nahuel`**, puesta en `user/nahuel`:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "TodoElAlmacenamiento",
      "Effect": "Allow",
      "Action": "s3:*",
      "Resource": "arn:aws:s3:::red-calafate-*"
    },
    {
      "Sid": "NoVerPrestamos",
      "Effect": "Deny",
      "Action": "s3:*",
      "Resource": "arn:aws:s3:::*prestamos*"
    }
  ]
}
```

**`deposito-catalogo`**, puesta en el depósito `red-calafate-catalogo`:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "LeeElCatalogoWeb",
      "Effect": "Allow",
      "Principal": { "AWS": "arn:aws:iam::111122223333:role/catalogo-web" },
      "Action": "s3:GetObject",
      "Resource": "arn:aws:s3:::red-calafate-catalogo/*"
    },
    {
      "Sid": "SinRevisarNoSale",
      "Effect": "Deny",
      "Principal": { "AWS": "arn:aws:iam::111122223333:role/catalogo-web" },
      "Action": "s3:GetObject",
      "Resource": "arn:aws:s3:::red-calafate-catalogo/*",
      "Condition": {
        "StringNotEquals": { "s3:ExistingObjectTag/estado": "publicado" }
      }
    }
  ]
}
```

**`deposito-planillas`**, puesta en el depósito `red-calafate-planillas`:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "CeliaAdministra",
      "Effect": "Allow",
      "Principal": { "AWS": "arn:aws:iam::111122223333:user/celia" },
      "Action": "s3:*",
      "Resource": [
        "arn:aws:s3:::red-calafate-planillas",
        "arn:aws:s3:::red-calafate-planillas/*"
      ]
    },
    {
      "Sid": "NadieBorra",
      "Effect": "Deny",
      "Principal": "*",
      "Action": "s3:DeleteObject",
      "Resource": "arn:aws:s3:::red-calafate-planillas/*"
    }
  ]
}
```

Y estos son los pedidos. «Leer» es `s3:GetObject`; «guardar», `s3:PutObject`; «borrar», `s3:DeleteObject`; «listar», `s3:ListBucket`.

| N.º | Quién | Pide | Datos que trae |
| --- | --- | --- | --- |
| 1 | `role/copias` | Guardar `red-calafate-copias/2027-03-14.db` | — |
| 2 | `role/asistente-consultas` | Leer `red-calafate-catalogo/fichas/0457.json` | `s3:ExistingObjectTag/estado` = `publicado` |
| 3 | `role/asistente-consultas` | Leer `red-calafate-planillas/prestamos/2027-02.csv` | — |
| 4 | `role/copias` | Leer `red-calafate-copias-viejas/2019/socios.db` | — |
| 5 | `user/nahuel` | Leer `red-calafate-nahuel/manual-prestamos.pdf` | — |
| 6 | `role/catalogo-web` | Leer `red-calafate-catalogo/fichas/0458.json` | Ninguno: la ficha no tiene etiqueta |
| 7 | `role/asistente-consultas` | Leer `red-calafate-catalogo/fichas/0458.json` | Ninguno: la ficha no tiene etiqueta |
| 8 | `user/celia` | Borrar `red-calafate-planillas/turnos/2026.csv` | — |
| 9 | `role/asistente-consultas` | Listar `red-calafate-catalogo` | `s3:prefix` = `fichas/` |
| 10 | `role/catalogo-web` | Leer `red-calafate-catalogo/fichas/0457.json` | `s3:ExistingObjectTag/estado` = `publicado` |

Para cada uno, en papel:

1. qué políticas lo tocan: la de quien pide y la del depósito, si las hay;
2. el resultado: **permitido**, **está prohibido**, **no hay permiso** o **no lo puedo evaluar**;
3. la línea que decidió, por su `Sid`. Una sola. Si no hay permiso, «ninguna», y al lado la línea que estuvo más cerca y qué le faltó.

Decidí por lo que está escrito, no por lo que te parece que la Red querría. **Marcá los dos en los que tenés menos seguridad.**

**Para retomar:** guardá la hoja. No la corrijas todavía.

## 3. Completar el evaluador (45 min)

1. Conseguí el laboratorio, si no lo tenés: [descargá el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo. Abrí la terminal y entrá en su carpeta:

   ```sh
   cd ciberseguridad-main/tramos/nube/labs/02-leer-una-politica
   python3 evaluar.py preparar
   ```

   `preparar` crea `trabajo/`, con `evaluador.py` y tres tablas para completar. En Windows, el comando puede ser `py` en lugar de `python3`; no lo probamos ahí.
2. Pasá tu hoja a `trabajo/diez.csv`, con un editor de texto: en `previsto`, el resultado; en `linea`, un solo `Sid`, o «ninguna». Dejá `explicacion` vacía. **Hacelo antes de programar.**
3. Abrí `trabajo/evaluador.py`. Contesta la misma pregunta que vos, y le faltan cuatro partes. Cada una dice `raise NotImplementedError`: reemplazá ese renglón por tu código. Mirá primero `accion_coincide`, que está resuelta y se parece al hueco 1.

   | Hueco | Función | Qué devuelve |
   | --- | --- | --- |
   | 1 | `recurso_coincide(sentencia, pedido)` | `True` si algún patrón de `Resource` coincide con `pedido["recurso"]`. Acá las mayúsculas importan |
   | 2 | `desconocido(sentencia)` | El nombre del primer elemento que no esté en `ELEMENTOS`, o del primer operador de `Condition` que no esté en `OPERADORES`. Si no hay, `None`. `sentencia` es un diccionario: `for elemento in sentencia` recorre los nombres. `Condition` puede no estar |
   | 3 | `comparacion_cumple(operador, valores, valor)` | `True` o `False`. `valores` es la lista de la política; `valor`, el dato del pedido, o `None` si no vino |
   | 4 | El final de `decidir(pedido, politicas)` | El resultado y el `Sid` que decidió; `SIN_PERMISO, None` si no fue ninguno |

   Ya vienen hechas, en `piezas.py`: `coincide(patron, texto)`, que entiende `*` y `?`; `como_lista(valor)`, porque un valor solo se puede escribir sin lista; y `sentencias(politicas)`, que recorre todas las líneas. La regla del recorte también está puesta: si una política que toca el pedido tiene algo desconocido, se contesta `NO_SE`, aunque otra línea alcanzara para decidir. Es más prudente que AWS, que sí sabe leerlo.
4. **Antes de probarlo**, escribí en papel qué tienen que dar `StringEquals`, `StringLike` y `StringNotEquals` cuando `valor` es `None`.
5. Con los cuatro completos, comprobá:

   ```sh
   python3 revisar.py evaluador
   ```

   Lo prueba con 36 casos chicos. Cada `FALLA` dice qué se esperaba y, si es de los huecos 1 a 3, cuál mirar. Corregí de a uno. Vale cualquier programa que dé esos resultados.

   Si una falla te frena más de 15 minutos, volvé a la lectura de esa parte: el hueco 1 es de la segunda; el 2 y el 3, de la tercera; el 4, de la primera.

**Para retomar:** guardá `trabajo/`. **Podés cortar acá.**

## 4. Lo previsto y lo obtenido (15 min)

1. **Predecí** cuántas de tus diez respuestas van a coincidir, y corré:

   ```sh
   python3 evaluar.py tabla diez
   ```

   La tabla queda también en `trabajo/tabla-diez.txt`.
2. Donde difiera, no cambies `previsto`: volvé a la política, buscá la línea y escribí en `explicacion` qué no habías mirado. Si lleva comas, va entre comillas dobles.
3. Mirá los pedidos 6 y 7: es la misma ficha. Escribí por qué uno está prohibido y el otro no tiene permiso.
4. ¿Qué respuestas dicen lo que está en la política y **no** lo que la Red querría? Puede haber más de una, y no hay una lista única. Anotá cuáles y qué dato del caso te lo hace pensar. No las arregles.

**Para retomar:** guardá `trabajo/`.

## 5. Cuatro trampas (20 min)

En la carpeta `trampas/` hay otras cinco políticas: son propuestas para la Red, y reemplazan a las de la parte 2. Abrilas con el editor. `adjuntas.json` dice dónde está puesta cada una.

| N.º | Quién | Pide | Datos que trae |
| --- | --- | --- | --- |
| 1a | `user/celia` | Leer `red-calafate-celia/notas.txt` | — |
| 1b | `user/celia` | Guardar `red-calafate-celia/carta-a-socios.txt` | — |
| 2a | `role/copias` | Leer `red-calafate-copias-viejas/2019/socios.db` | — |
| 2b | `role/catalogo-web` | Leer `red-calafate-catalogo-privado/precios.csv` | — |
| 3a | `role/asistente-consultas` | Leer `red-calafate-fichas/0460.json` | Ninguno: no tiene etiqueta |
| 3b | `role/asistente-consultas` | Leer `red-calafate-fotos/0460.jpg` | Ninguno: no tiene etiqueta |
| 4a | `role/copias` | Leer `red-calafate-planillas/prestamos/2027-02.csv` | — |
| 4b | `role/asistente-consultas` | Leer `red-calafate-planillas/prestamos/2027-02.csv` | — |
| 4c | `role/copias` | Lo mismo que 4a, **mañana** | — |
| 4d | `role/asistente-consultas` | Lo mismo que 4b, **mañana** | — |

«Mañana» quiere decir que a la política de esa identidad le sumaron una línea, `PermisoDeManana`, que le permite justo ese pedido.

1. Completá `trabajo/trampas.csv` antes de correr nada.
2. Compará:

   ```sh
   python3 evaluar.py tabla trampas
   ```

3. Explicá cada diferencia en su renglón. Después escribí, en papel, una oración por trampa: qué cambia entre `a` y `b`, y entre hoy y mañana.

**Para retomar:** guardá `trabajo/`.

## 6. La imprenta (20 min)

En papel y **sin ayuda**. Caso ficticio, nuevo. Estas son todas las políticas de la cuenta de una imprenta cooperativa.

**`identidad-presupuestos`**, puesta en `role/presupuestos`, un programa:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "LeerPedidos",
      "Effect": "Allow",
      "Action": "s3:GetObject",
      "Resource": "arn:aws:s3:::imprenta-ejemplo-pedidos/202?/*"
    },
    {
      "Sid": "SalvoReservadas",
      "Effect": "Allow",
      "Action": "s3:GetObject",
      "Resource": "arn:aws:s3:::imprenta-ejemplo-facturas/*",
      "Condition": {
        "StringNotEquals": { "s3:ExistingObjectTag/tipo": "reservada" }
      }
    }
  ]
}
```

**`identidad-ramiro`**, puesta en `user/ramiro`:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "CasiTodo",
      "Effect": "Allow",
      "NotAction": "s3:DeleteObject",
      "Resource": "*"
    }
  ]
}
```

**`deposito-pedidos`**, puesta en el depósito `imprenta-ejemplo-pedidos`:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "OlgaTrabaja",
      "Effect": "Allow",
      "Principal": { "AWS": "arn:aws:iam::111122223333:user/olga" },
      "Action": [
        "s3:GetObject",
        "s3:PutObject"
      ],
      "Resource": "arn:aws:s3:::imprenta-ejemplo-pedidos/*"
    },
    {
      "Sid": "CerradosNoCambian",
      "Effect": "Deny",
      "Principal": "*",
      "Action": "s3:PutObject",
      "Resource": "arn:aws:s3:::imprenta-ejemplo-pedidos/2025/*"
    }
  ]
}
```

La imprenta quiere que `role/presupuestos` lea los pedidos en curso y **solo las facturas marcadas como comunes**, con la etiqueta `tipo` en `comun`.

| N.º | Quién | Pide | Datos que trae |
| --- | --- | --- | --- |
| a | `role/presupuestos` | Leer `imprenta-ejemplo-pedidos/2026/0031.json` | — |
| b | `role/presupuestos` | Leer `imprenta-ejemplo-facturas/0088.pdf` | Ninguno: no tiene etiqueta |
| c | `user/olga` | Guardar `imprenta-ejemplo-pedidos/2025/0912.json` | — |
| d | `user/ramiro` | Leer `imprenta-ejemplo-pedidos/2026/0031.json` | — |
| e | `user/olga` | Leer `imprenta-ejemplo-facturas/0088.pdf` | — |
| f | `role/presupuestos` | Leer `imprenta-ejemplo-pedidos/2026-anulados/0004.json` | — |

1. Decidí los seis con las reglas y el recorte de la clase, y pasalos a `trabajo/caso.csv`.
2. De los que se rechazan, ¿cuáles seguirían rechazados si mañana le sumaran a esa identidad un `Allow` para ese mismo pedido? Decí por qué.
3. Una de las seis respuestas no es la que la imprenta quiere. ¿Cuál es, y qué línea la causa? Escribí cómo la cambiarías.

Recién entonces compará:

```sh
python3 evaluar.py tabla caso
python3 revisar.py
```

El segundo comando revisa tu evaluador y las tres tablas. No lee si tus explicaciones son buenas, ni tus respuestas en papel: eso lo comparás con la solución.

**Para retomar:** guardá todo antes de abrir la solución.
