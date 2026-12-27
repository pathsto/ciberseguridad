# Solución: doce conexiones y dos reglas

Tus palabras y tu programa pueden ser otros. Lo que se compara es qué falta, qué regla decide y dónde se arregla. Las salidas son de este laboratorio, con el programa de abajo.

## 1. Las dos páginas

1. **Las reglas.** Cada una vale para la entrada o para la salida, «not both». Las respuestas de una conexión permitida pasan, y no se puede escribir una regla que las rechace. Entre 900 y 1000 vale la de 900. Con la misma prioridad gana la que rechaza. Que una sea más específica no cuenta: «Target specificity does not matter». Una regla que nombra una cuenta de servicio vale también para las máquinas nuevas que la usen. Una etiqueta la puede cambiar quien puede editar la máquina. Para poner una cuenta de servicio hace falta, además, el rol *Service Account User* sobre esa cuenta.
2. **Las rutas.** Un destino, que es un rango, y un próximo salto (*next hop*). No hay un aparato: «There is no physical device that's assigned to the network».

## 2. Las doce

```text
c-01  192.0.2.77 → base:5432          falta dirección pública   -
c-02  192.0.2.77 → sitio:443          llega                     r-1
c-03  sitio → base:5432               llega                     r-2
c-04  copias → 192.0.2.200:443        falta dirección pública   -
c-05  192.0.2.77 → sitio:22           llega                     r-4
c-06  192.0.2.77 → sitio-nuevo:443    falta permiso             ninguna, por defecto
c-07  sitio-nuevo → base:5432         llega                     r-2
c-08  asistente → 192.0.2.200:443     falta ruta                -
c-09  203.0.113.24 → sitio-nuevo:22   falta permiso             r-5
c-10  base → sitio:443                falta permiso             r-8
c-11  asistente → sitio:8080          llega                     r-7
c-12  asistente → base:5432           falta permiso             r-9
```

Las que más se fallan:

- **c-03.** r-8 no deja que la base empiece conexiones, y acá la empieza el sitio. Contestar no es empezar.
- **c-08.** El asistente tiene dirección pública y no alcanza: su subred no tiene ruta a internet.
- **c-09.** r-6 nombra a la biblioteca y no decide: r-5 va antes.
- **c-10.** r-1 deja entrar a cualquiera al sitio. La conexión se corta antes, en la salida de la base.
- **c-12.** Hay dos motivos: r-9 en la salida y, en la entrada, ninguna regla que la permita. Se anota el primero.

## 3. El programa

El hueco 1:

```python
    return ip_address(direccion) in ip_network(rango)
```

El hueco 2:

```python
    for ruta in red["rutas"]:
        if maquina["subred"] in ruta["subredes"] and contiene(ruta["destino"], direccion):
            return True
    return False
```

El hueco 3:

```python
    elegida = None
    for regla in reglas:
        if elegida is None or regla["prioridad"] < elegida["prioridad"]:
            elegida = regla
        elif regla["prioridad"] == elegida["prioridad"] and regla["accion"] == "rechazar":
            elegida = regla
    return elegida
```

El hueco 4:

```python
    for maquina, sentido, otra in partes:
        if not hay_ruta(red, maquina, otra["direccion"]):
            return SIN_RUTA, None
    for maquina, sentido, otra in partes:
        permitido, regla = permiso(red, maquina, sentido, otra, puerto)
        if not permitido:
            return SIN_PERMISO, regla
    return LLEGA, regla
```

```text
El programa (huecos 1 a 4)
bien   los 483 casos dan lo que tienen que dar
```

**`copias` hacia afuera.** Con dirección pública, ahora falta la ruta:

```text
copias → 192.0.2.200:443        falta ruta                -
```

El permiso estaba, porque la salida se permite por defecto. Haría falta también una ruta, y esa ruta valdría para toda la subred, también para `base`. A `base` la seguirían frenando la falta de dirección pública y r-8, pero ya no la falta de ruta. Antes de hacerlo conviene preguntar si `copias` necesita salir a internet.

**Con el número más grande** cambian dos. En c-05 pasa a decidir r-5, y no se llega. En c-09 decide r-6, y se llega. Las otras no cambian, porque en cada punta habla una sola regla, o ninguna.

**La identidad.** r-2 nombra la identidad `sitio`, y `sitio-nuevo` la tiene: entra a la base. r-1 nombra el grupo `web`, y no lo tiene: nadie entra por el 443. Ponerle la identidad `sitio` a una máquina es darle la base. Tendría que poder hacerlo solo quien administra esas máquinas, y se escribe en la política de acceso, no en las reglas de red.

## 4. Las dos reglas

**La temporal es r-4.** Su nota dice «hasta el 9 de abril», y es 14. Deja entrar por el 22 al grupo `web`, que es `sitio`, desde `0.0.0.0/0`: todo internet y también otras máquinas de la Red, como `sitio-nuevo`.

**La que no hace nada es r-6.** r-5 rechaza el puerto 22 desde cualquier lado con prioridad 900, y r-6 tiene 1000. Por eso Nahuel no podía entrar. En lugar de cambiar el orden, puso r-4, con 500.

Si solo se borra r-4, nadie entra: tampoco la biblioteca. Una corrección: borrar r-4 y pasar r-6 a 800.

```json
{"id": "r-6", "sentido": "entrada", "prioridad": 800, "accion": "permitir", "aplica_a": "todas", "otra_punta": "203.0.113.24/32", "puertos": [22], "nota": "administración desde la biblioteca"}
```

```text
Las reglas corregidas
bien   la biblioteca administra el sitio y el sitio nuevo, nadie más entra por el 22, y el resto quedó igual
```

De las doce cambian dos: c-05 deja de llegar, por r-5, y c-09 llega, por r-6.

**También sirven otras.** Se puede pasar r-5 a un número más grande que el de r-6. O borrar r-4 y r-5: lo que nadie permite se rechaza por defecto. Eso deja menos reglas, y se pierde un cuidado: si mañana alguien suma un permiso ancho con prioridad 1000, r-5 ya no está para frenarlo. **No sirve** achicar r-4 a la dirección de la biblioteca y nada más: arregla `sitio`, deja afuera a `sitio-nuevo`, y r-6 sigue sin decidir.

**Las conexiones abiertas.** En Google, el cambio vale para las nuevas. Hay que buscar las sesiones de administración que sigan abiertas en `sitio` y cerrarlas. Y como estuvo abierto a todo internet, mirar en los registros de `sitio` quién entró: borrar la regla no lo dice.

## 5. Los seis casos

| | Lo resuelve | Por qué |
| --- | --- | --- |
| 1 | política | El pedido va al proveedor, no a una máquina de la Red |
| 2 | política | La clave está en otra computadora y sirve desde ahí. Se retira |
| 3 | red | Es una conexión con una máquina propia, y la deja entrar una regla |
| 4 | las dos | El puerto y el permiso son dos excesos. Cada arreglo deja el otro |
| 5 | política | Al panel se entra con una cuenta, desde cualquier lado |
| 6 | red | Es una conexión entre dos máquinas propias, sin credencial de la nube |

- **El 2** se confunde con el 6 porque los dos hablan de copias. Cerrar la red de la máquina `copias` no toca una clave que está en otro lado.
- **El 4** parece resuelto con el puerto cerrado. El permiso de más sigue: lo puede usar un error del programa.
- **A quien propone cerrar los puertos en el caso 1** le mostraría dónde está la planilla: en un depósito, que no figura entre las cinco máquinas ni en las reglas. La prueba es pedir el archivo sin cuenta, antes y después.

## 6. El astillero

```text
x-1   192.0.2.77 → planos:443         llega                     a-1
x-2   planos → archivo:8443           falta permiso             a-4
x-3   planos → 192.0.2.200:443        falta permiso             ninguna, por defecto
x-4   192.0.2.77 → medidas:443        falta ruta                -
x-5   archivo → planos:22             falta permiso             a-7
x-6   medidas → planos:22             llega                     a-6
```

- **x-3 es la que cambiaría.** Acá la salida se rechaza por defecto, y ninguna regla deja que `planos` salga a internet. Con los valores de la Red, llegaría.
- **x-1 no cambia:** la conexión la empieza alguien de afuera, y la respuesta de `planos` no necesita una regla de salida.
- **x-2** tiene dos reglas que la permiten, una por punta. Y a-4, con 700, rechaza todo lo que viene de `oficina`, antes que a-3.
- **x-5** es un empate: a-6 permite y a-7 rechaza, las dos con 700. Gana la que rechaza. En **x-6**, a-7 no habla de `medidas`, y queda a-6.
