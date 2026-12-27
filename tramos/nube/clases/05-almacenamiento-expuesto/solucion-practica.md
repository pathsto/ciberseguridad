# Solución: ocho depósitos y un enlace

Tus palabras y tus programas pueden ser otros. Lo que se compara es a quién le llega, la regla y el porqué. Las salidas son de este laboratorio, con los programas de abajo.

## 1. Las tres páginas

1. `AllUsers` y `AuthenticatedUsers`. La organización de quien pide está en la lista de valores fijos; la etiqueta del archivo, no. Por eso, para AWS, la política de la página del catálogo **es pública** aunque pida una etiqueta, y está bien: es lo que la Red quiere. La del boletín no lo es.
2. Al prender el bloqueo, los permisos abiertos siguen escritos y quedan sin efecto. Al apagarlo, vuelven a valer. La página de AWS dice lo mismo del suyo. A los enlaces firmados no los frena: «are not affected by public access prevention».
3. Cualquiera que tenga el enlace, con cuenta o sin ella, hasta que venza o se cambie la clave con la que se firmó.

## 2 y 4. Los ocho depósitos

```text
depósito                hoy                    regla            sin bloqueo            difiere
red-calafate-pagina     cualquiera             LaPagina         cualquiera
red-calafate-fotos      cualquiera             SalvoBorradores  cualquiera
red-calafate-actas      cualquiera con cuenta  lista            cualquiera con cuenta
red-calafate-talleres   cualquiera             lista            cualquiera
red-calafate-socios     nadie de afuera        AfueraNo         nadie de afuera
red-calafate-boletin    nadie de afuera        ninguna          nadie de afuera
red-calafate-planillas  nadie de afuera        bloqueo          cualquiera
red-calafate-copias     nadie de afuera        ninguna          nadie de afuera
Coinciden 8 de 8.
```

- **pagina:** abierto a propósito. El archivo tiene la etiqueta que la línea pide.
- **fotos:** la línea deja salir todo lo que **no** sea borrador. La foto no tiene etiqueta, así que sale, aunque nadie la haya revisado.
- **actas:** la política nombra solo a la coordinación. La lista le da `READ` a `AuthenticatedUsers`, que es cualquiera con una cuenta de AWS. Si no tenés cuenta, no llegás; hacerte una no depende de la Red.
- **talleres:** igual que el anterior, y peor: `AllUsers` es cualquiera.
- **socios:** la lista lo abre y `AfueraNo` lo prohíbe a quien no es de la organización. Alguien sin cuenta no trae ese dato, así que «distinto de `o-ejemplo2027`» se cumple.
- **boletin:** dice `"*"` y no está abierto. Pide **igual** a la organización, y quien es de afuera no cumple.
- **planillas:** `PruebaDeLectura` lo abre y el bloqueo lo tapa. `NadieBorra` nombra a cualquiera, pero habla de borrar.
- **copias:** la única línea nombra al programa. El bloqueo está prendido y no tapa nada.

Los dos últimos hoy dan el mismo resultado y no son lo mismo. Eso es lo que muestra la columna «sin bloqueo».

## 3. La función

El hueco 1:

```python
    principal = sentencia["Principal"]
    if isinstance(principal, dict):
        principal = principal["AWS"]
    return "*" in como_lista(principal)
```

El hueco 2:

```python
    grupo = None
    for quien, permiso in permisos_de_lista(deposito):
        if permiso in ("READ", "FULL_CONTROL"):
            if quien == GRUPO_TODOS:
                return CUALQUIERA
            if quien == GRUPO_CON_CUENTA:
                grupo = CON_CUENTA
    return grupo
```

El hueco 3:

```python
    if prohibe:
        return NADIE, prohibe
    if not abre and not grupo:
        return NADIE, None
    if bloqueo:
        return NADIE, BLOQUEO
    if abre:
        return CUALQUIERA, abre
    return grupo, LISTA
```

El error más común es preguntar primero por el bloqueo. A quién le llega da bien, pero dice «bloqueo» donde nada lo abría, y se pierde la diferencia entre `planillas` y `copias`.

```text
Quién llega (huecos 1 a 3)
bien   los 21 casos dan lo que tienen que dar
```

Eso muestra que acierta en esos casos. **No muestra** que decida como AWS: no lee otras condiciones, ni permisos dados a otra cuenta en particular, ni las otras puertas del servicio. Y alguien de afuera no es el único riesgo: tampoco mira qué puede cada persona de la Red.

## 4. El arreglo

Hay **cinco** con una regla de más. Cuatro le abren el archivo a alguien de afuera, hoy o sin el bloqueo. El quinto, `socios`, se lo abre a toda la Red:

| Depósito | Qué cambiar |
| --- | --- |
| `red-calafate-fotos` | En `SalvoBorradores`, pedir `StringEquals` con `publicado`. Conviene cambiarle también el nombre |
| `red-calafate-actas` | Sacar de `lista` el permiso para `AuthenticatedUsers` |
| `red-calafate-talleres` | Sacar de `lista` el permiso para `AllUsers` |
| `red-calafate-planillas` | Borrar la línea `PruebaDeLectura` |
| `red-calafate-socios` | Sacar de `lista` el permiso para `AllUsers`. `AfueraNo` puede quedar |

La condición de las fotos queda así:

```json
"Condition": {
  "StringEquals": {
    "s3:ExistingObjectTag/estado": "publicado"
  }
}
```

En `red-calafate-socios`, `AfueraNo` frena a quien no es de la organización. A alguien de la Red no lo alcanza, y la lista le da `READ` a todos: lo puede leer otra persona u otro programa, y tenía que ser solo `role/coordinacion`. La función no lo muestra, porque contesta por alguien de afuera.

```text
Arreglo (trabajo/depositos/)
bien   los 23 pedidos dan lo que la Red quiere, también sin el bloqueo general
```

**Otras maneras que valen.** En `fotos`, sumar un `Deny` para lo que no está publicado. En `planillas`, dejar `PruebaDeLectura` solo para Celia. **Lo que no alcanza:** en `actas` o `talleres`, sumar un `Deny` como `AfueraNo` y dejar la lista: cierra para afuera, y sigue abierto para toda la Red. Tampoco ponerle la etiqueta `borrador` a la foto: arregla esa, y la próxima sin etiqueta sale igual.

**Prender el bloqueo de la cuenta `pagina`** cierra las actas, los talleres y las fotos de un golpe, y también la página del catálogo. Como medida para la próxima hora puede servir. Para que quede, conviene pasar a la cuenta interna todo lo que no se publica: así, lo que se guarde ahí mañana tiene el bloqueo.

Que hoy estén abiertos no dice si alguien los leyó. Eso se busca en los registros, si estaban prendidos.

## 5. El enlace

```text
caso  obtenido                difiere
1     entra
2     entra
3     se rechaza: firma
4     se rechaza: firma
5     se rechaza: vencido
6     se rechaza: clave
7     entra
Coinciden 7 de 7.
```

- **2:** nada en el enlace dice para quién era.
- **4:** no se rechaza por vencido. La fecha nueva todavía no llegó; lo que falla es la firma, porque la fecha está adentro del texto firmado.
- **6 y 7:** retirar una clave corta lo que firmó esa clave, y nada más.

El hueco 4:

```python
    return hmac.new(secreto.encode(), texto_a_firmar(pedido).encode(), "sha256").hexdigest()
```

El hueco 5:

```python
    if pedido["clave"] not in claves:
        return CLAVE
    esperada = firmar(claves[pedido["clave"]], pedido)
    if not hmac.compare_digest(esperada, pedido["firma"]):
        return FIRMA
    if ahora >= pedido["vence"]:
        return VENCIDO
    return ENTRA
```

El vencimiento va después de la firma: antes de comprobarla, esa fecha la pudo escribir cualquiera.

El enlace armado es este, en un solo renglón:

```text
https://almacen.example/red-calafate-planillas/turnos/2027-03.csv?clave=enlaces-marzo&vence=2027-03-15T10:15:00Z&firma=4383caabfdd43de6fc212a7ac4c65d669cb1fcf08ec62d896e95c3c88d9a4b96
```

Tiene la ruta, el nombre de la clave, el vencimiento y la firma. No dice para quién es. Al abrirlo a las 10:05:

```text
cuenta interna, bloqueo general: prendido
entra
```

Con la copia alterada, en cualquier dato, da `se rechaza: firma`. Si cambiaste el nombre de la clave por uno que no existe, da `se rechaza: clave`: también vale. Después de retirar la clave:

```text
cuenta interna, bloqueo general: prendido
se rechaza: clave
```

**Los otros veinte enlaces** también se cortaron, los haya recibido quien correspondía o no. Por eso ayuda usar una clave distinta para cada uso.

**El bloqueo.** La frase es la de «Considerations», en la página de Google: los enlaces firmados «are not affected by public access prevention». Tiene sentido con lo demás: el bloqueo alcanza a los permisos dados a todos, y un enlace usa el permiso de quien firmó.

## 6. El teatro y las dos propuestas

```text
depósito                hoy                    regla            sin bloqueo            difiere
teatro-ejemplo-afiches  nadie de afuera        ninguna          nadie de afuera
teatro-ejemplo-elenco   nadie de afuera        bloqueo          cualquiera con cuenta
teatro-ejemplo-entradas nadie de afuera        bloqueo          cualquiera
teatro-ejemplo-prensa   no lo puedo evaluar    IpAddress        no lo puedo evaluar
Coinciden 4 de 4.
```

**Antes de apagar el bloqueo:**

- **entradas:** es lo más urgente. `VerEntradas` lo abre a cualquiera, y `ReservadoNo` frena solo lo que tiene la etiqueta `reservado`. A la lista de compradores nadie se la puso. Hay que borrar `VerEntradas` o darle ese permiso solo a quien trabaja ahí.
- **elenco:** sacar el permiso para `AuthenticatedUsers` de la lista. En `mirar` parece cerrado, y lo está solo por el bloqueo.
- **prensa:** `DesdeElDiario` usa una condición sobre la dirección desde donde se pide, y la clase no la lee. No es «cerrado» ni «abierto»: falta averiguar qué hace y si esa línea se sigue usando. Tampoco alcanza con decir que hoy la tapa el bloqueo: para AWS, una política limitada a pocas direcciones fijas no es pública, y el bloqueo no la toca. Si ya sabías leerla y anotaste que alcanza solo a esas direcciones, tu lectura de AWS es correcta; con el recorte de la clase, la respuesta es que no se puede evaluar.
- **afiches:** el nombre del depósito engaña. El archivo es un contrato, tiene otra etiqueta y no sale. Un afiche sale solo si tiene `tipo` en `afiche`: hay que revisar que la tengan, y que no la tenga nada más.

También vale no apagarlo: poner los afiches en una cuenta aparte.

**Cifrar el disco** protege si alguien se lleva el disco o lee los datos sin pasar por el servicio. Acá el archivo lo entrega el servicio, que tiene la clave y lo descifra para quien la lista deja pasar: cualquiera.

**Cerrar los puertos del router** protege a las máquinas de la biblioteca de lo que viene de afuera. Acá el pedido va de quien lo hace al proveedor, y no pasa por ese router.

El arreglo es el de la parte 4: sacar de la lista el permiso para `AllUsers`.
