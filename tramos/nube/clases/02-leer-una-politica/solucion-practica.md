# Solución: diez pedidos y un evaluador

Tus palabras y tu programa pueden ser otros. Lo que se compara es el resultado, la línea y el porqué. Las salidas son de este laboratorio, con el evaluador de abajo.

## 1. Las tres páginas

1. *Implicit deny*: el rechazo con el que empieza todo pedido. *Explicit deny*: una sentencia `Deny` que se aplica. Con encontrar una sola, la decisión final es rechazar.
2. En el depósito `-logs` decide `DenyS3Logs`. En el otro lo permiten las dos políticas, y alcanzaba con una. Y sí: `*log*` alcanza a `red-calafate-catalogo`, porque cata**log**o tiene esas tres letras. El comodín no sabe que «log» quería decir «registro».
3. La condición da falso. Con un operador negado, da verdadero.

La página dice que la política del depósito especifica que solo Carlos puede entrar. Leelo junto con el recuadro «Important»: si otra persona de la cuenta tuviera un `Allow` en su propia política, y ningún `Deny`, también entraría. Un `Allow` para una persona no es un `Deny` para las demás.

## 2 y 4. Los diez pedidos

```text
pedido  previsto                obtenido                qué decidió         difiere
1       permitido               permitido               GuardarCopias
2       permitido               permitido               LeerPublicado
3       no hay permiso          no hay permiso          ninguna línea
4       permitido               permitido               GuardarCopias
5       está prohibido          está prohibido          NoVerPrestamos
6       está prohibido          está prohibido          SinRevisarNoSale
7       no hay permiso          no hay permiso          ninguna línea
8       está prohibido          está prohibido          NadieBorra
9       permitido               permitido               ListarFichas
10      permitido               permitido               LeeElCatalogoWeb
Coinciden 10 de 10.
```

- **1.** La acción está en la lista y el nombre coincide con `red-calafate-copias*`.
- **2.** La ficha está en el depósito y la etiqueta es igual.
- **3.** Lo tocan dos políticas y ninguna línea coincide: las del agente hablan del catálogo, y `CeliaAdministra`, de Celia. `NadieBorra` nombra a cualquiera, pero solo para borrar.
- **4.** El `*` va pegado a `copias`, sin barra: `red-calafate-copias-viejas` empieza igual.
- **5.** `TodoElAlmacenamiento` lo permite, pero `NoVerPrestamos` coincide: el manual tiene `prestamos` en el nombre. Quisieron tapar las planillas y taparon algo de Nahuel.
- **6.** `LeeElCatalogoWeb` coincide. `SinRevisarNoSale` también: sin etiqueta, `StringNotEquals` se cumple.
- **7.** La más cercana es `LeerPublicado`, y le falta la condición: sin etiqueta, `StringEquals` no se cumple. `SinRevisarNoSale` nombra solo a `role/catalogo-web`.
- **8.** `s3:*` incluye borrar, así que `CeliaAdministra` coincide. `NadieBorra` nombra a cualquiera, y gana.
- **9.** `fichas/*` coincide con `fichas/`, porque `*` puede ser nada. El recurso es el depósito, sin barra, como en la línea.
- **10.** `role/catalogo-web` no tiene política propia. Alcanza con el `Allow` del depósito. La etiqueta es igual, así que `SinRevisarNoSale` no coincide.

**6 y 7, la misma ficha:** en el 6 hay un `Deny` que se cumple porque el dato falta. En el 7 hay un `Allow` que no se cumple porque el dato falta. Los dos rechazan, y solo el primero aguanta que alguien sume un `Allow`.

**Las que la Red no querría:** la más seria es la **4**. El programa hace la copia nocturna, y puede leer una base vieja con datos de socios que esa tarea no nombra. La **5** también vale: a Nahuel le tapa un manual. Si anotaste otra, fijate que lo que la Red quiere salga del caso y no de una suposición.

## 3. El evaluador

El hueco 1:

```python
    for patron in como_lista(sentencia["Resource"]):
        if coincide(patron, pedido["recurso"]):
            return True
    return False
```

El hueco 2:

```python
    for elemento in sentencia:
        if elemento not in ELEMENTOS:
            return elemento
    for operador in sentencia.get("Condition", {}):
        if operador not in OPERADORES:
            return operador
    return None
```

Pregunta por lo que **conoce**, no por lo que no conoce. Si buscara solo `NotAction`, se le pasarían `NotResource` y todo lo demás.

El hueco 3:

```python
    if operador == "StringNotEquals":
        return valor not in valores
    if valor is None:
        return False
    if operador == "StringEquals":
        return valor in valores
    return any(coincide(patron, valor) for patron in valores)
```

Con `None`: `StringEquals` y `StringLike` dan `False`; `StringNotEquals` da `True`.

El hueco 4:

```python
    permiso = None
    for sid, sentencia in sentencias(politicas):
        if sentencia_coincide(sentencia, pedido):
            if sentencia["Effect"] == "Deny":
                return PROHIBIDO, sid
            permiso = permiso or sid
    if permiso:
        return PERMITIDO, permiso
    return SIN_PERMISO, None
```

Un `Allow` se anota y se sigue leyendo. El error más común es contestar «permitido» ahí mismo: anda hasta que hay un `Deny` más abajo. También vale recorrer dos veces: primero los `Deny`, después los `Allow`.

```text
Evaluador
bien   los 36 casos dan lo que tienen que dar
```

Que pasen los 36 casos muestra que acierta en esos. **No muestra** que decida como AWS: el evaluador no lee otras cuentas, límites de permisos ni los demás tipos de política que nombra la página.

## 5. Las cuatro trampas

```text
pedido  previsto                obtenido                qué decidió         difiere
1a      permitido               permitido               SusArchivos
1b      está prohibido          está prohibido          SinSocios
2a      no hay permiso          no hay permiso          ninguna línea
2b      permitido               permitido               ElCatalogo
3a      no hay permiso          no hay permiso          ninguna línea
3b      permitido               permitido               FotosSalvoBorrador
4a      no hay permiso          no hay permiso          ninguna línea
4b      está prohibido          está prohibido          AsistenteAfuera
4c      permitido               permitido               PermisoDeManana
4d      está prohibido          está prohibido          AsistenteAfuera
Coinciden 10 de 10.
```

1. **El `Deny` que alcanza a lo propio.** El depósito es de Celia y su `Allow` lo cubre entero, pero la carta tiene `socios` en el nombre.
2. **El nombre que empieza igual.** Con `red-calafate-copias/*`, la barra corta en ese depósito. Con `red-calafate-catalogo*`, entra también `red-calafate-catalogo-privado`.
3. **El dato que no viene.** Las dos líneas son `Allow` y los dos archivos están sin etiqueta. «Igual a `publicado`» no se cumple; «distinto de `borrador`» sí, y la foto sale aunque nadie la haya revisado.
4. **Hoy se rechazan los dos, mañana no.** 4a no tenía permiso: con un `Allow` nuevo, pasa. 4b está prohibido: el mismo `Allow` no le sirve.

## 6. La imprenta

```text
pedido  previsto                obtenido                qué decidió         difiere
a       permitido               permitido               LeerPedidos
b       permitido               permitido               SalvoReservadas
c       está prohibido          está prohibido          CerradosNoCambian
d       no lo puedo evaluar     no lo puedo evaluar     NotAction
e       no hay permiso          no hay permiso          ninguna línea
f       no hay permiso          no hay permiso          ninguna línea
Coinciden 6 de 6.
```

1. - **a:** `202?` es `2026`, y después viene la barra.
   - **b:** la factura no tiene etiqueta, así que «distinto de `reservada`» se cumple.
   - **c:** `OlgaTrabaja` lo permite y `CerradosNoCambian` lo prohíbe a cualquiera.
   - **d:** la política de Ramiro usa `NotAction`. Si pusiste «permitido» porque buscaste qué quiere decir, tu lectura de AWS es correcta: permite todo menos borrar. Con el recorte de la clase, la respuesta es que no se puede evaluar, y eso es lo que un programa que no sabe leerlo tiene que decir.
   - **e:** el depósito de facturas no tiene política, y Olga tampoco. La línea que la nombra habla de pedidos.
   - **f:** después de `202` y un carácter, el patrón pide una barra, y hay un guion.
2. Sigue rechazado **c**, porque lo decide un `Deny`. **e** y **f** pasarían: los rechaza la falta de un `Allow`. Para comprobarlo:

   ```sh
   python3 evaluar.py pedir caso user/olga s3:PutObject \
     imprenta-ejemplo-pedidos/2025/0912.json --con-permiso
   python3 evaluar.py pedir caso user/olga s3:GetObject \
     imprenta-ejemplo-facturas/0088.pdf --con-permiso
   python3 evaluar.py pedir caso role/presupuestos s3:GetObject \
     imprenta-ejemplo-pedidos/2026-anulados/0004.json --con-permiso
   ```

   ```text
   está prohibido: CerradosNoCambian
   ```

   ```text
   permitido: PermisoDeManana
   ```

   La primera salida es la de **c**; la segunda, la de **e** y la de **f**.
3. La **b**, por `SalvoReservadas`. La imprenta quiere solo las marcadas como comunes, y esa línea deja pasar todo lo que no dice `reservada`, también lo que nadie marcó. Un arreglo es cambiar la condición por `"StringEquals": {"s3:ExistingObjectTag/tipo": "comun"}`. También vale sumar un `Deny` con `StringNotEquals` y `comun`. No alcanza con etiquetar la 0088: la próxima sin etiqueta vuelve a pasar.

> **Fuentes:** [Deny evaluation](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic_policy-eval-denyallow.html), [el ejemplo de Carlos](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic_policy-eval-basics.html) y [Condition operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html). Qué quiere decir `NotAction`, de [IAM JSON policy elements: NotAction](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_notaction.html). Son de Amazon Web Services, en inglés, solo enlazadas y con palabras propias.
