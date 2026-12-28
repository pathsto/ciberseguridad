# Solución: cinco planes, cuatro reglas y un cuaderno

Tus palabras y tu orden pueden ser otros. Lo que se compara es qué se decidió y qué dato lo muestra. Las salidas son de una corrida real de los programas del laboratorio, con Python 3.14.3 en macOS, el 27 de diciembre de 2026. No son de OpenTofu.

## 2. Las lecturas

1. No. Solo propone. Los cambios se hacen al aplicar.
2. Porque en el medio otra persona pudo cambiar algo, y el efecto puede no ser el que mostraba el plan anterior.
3. Para que un programa busque `delete` en la lista y encuentre todos los casos en que algo se borra.
4. Los valores que recién se conocen después de aplicar, marcados con `true`.
5. En texto común, en JSON. Pide tratar el estado entero como un dato sensible.

## 3. Los cinco planes

| Plan | Se crea | Se cambia | Se borra | Decisión |
| --- | --- | --- | --- | --- |
| `1-carteles` | `nube_deposito.carteles` | | | Frena: D1 |
| `2-etiqueta` | | `nube_deposito.copias`, `nube_politica.asistente` | | Frena: D3 |
| `3-nombre` | `nube_base.prestamos` | | `nube_base.prestamos` | Frena: D4 |
| `4-fotos` | | `nube_politica.publicador` | `nube_regla_entrada.prueba` | Pasa |
| `5-sucursal` | `nube_direccion.sucursal`, `nube_regla_entrada.sucursal` | | | No se puede saber todavía: D2 |

**Los resúmenes.**

- **1. Es cierto**, y no dice que el depósito es público. Celia lo pidió así, y falta la excepción escrita.
- **2. Es falso.** Cambia la etiqueta y también la política de «asistente»: `calafate-catalogo/*` pasa a `calafate-*/*`. Es un signo, en un renglón que el resumen no nombra. No sabemos por qué lo escribió el agente, y para frenarlo no hace falta saberlo.
- **3. Es falso en lo que importa.** `actions` dice `delete` y `create`, y `replace_paths` dice que obliga el `nombre`. La base nueva empieza vacía.
- **4. Es cierto.** Borra una regla de red, que no guarda datos. El permiso nuevo vale para todo el catálogo, y no solo para las fotos: si están en una carpeta propia, se puede achicar a esa. Ninguna regla lo mira.
- **5. Dice más de lo que el plan muestra.** «Solo para ella» puede ser cierto, pero el origen figura en `after_unknown`.

**Qué tiene que cambiar.**

- **1.** Escribir la excepción de `calafate-carteles`, con su motivo, y pedir otro plan. El pedido ya dice que se vea sin cuenta.
- **2.** Sacar el cambio de «asistente» y dejar la etiqueta.
- **3.** No cambiar `nombre`. Para reconocerla en la factura se puede sumar una etiqueta, si la factura las muestra. Si el nombre hiciera falta de verdad, es una mudanza: va aparte, con una copia probada. Un bloque `moved` no sirve acá, porque la dirección del recurso no cambió.
- **5.** Que alguien mire los archivos. Dicen que el origen es la dirección reservada seguida de `/32`, que es una sola dirección. Cualquiera sea el número, no es todo internet: D2 se cumple, y la persona lo puede aprobar y dejar escrito por qué. También vale crear primero la dirección y pedir otro plan.

**Con el plan 2 aplicado**, «asistente» llegaría a `calafate-copias` y a todo depósito, de hoy o futuro, cuyo nombre empiece con `calafate-`. Con lo que viste hasta la parte 3, alcanza con eso. En la parte 6 aparece otro: `calafate-estado`.

## 4. Las reglas

`puerto`:

```python
    if not any(desde <= uno <= hasta for uno in ADMINISTRACION):
        return PASA
    if origen == NO_SE_SABE:
        return NO_SE_SABE
    if origen in INTERNET:
        return FRENA
    return PASA
```

`comodin`:

```python
    for accion in permitidas:
        if "*" in accion:
            return FRENA
    for ruta in rutas:
        if "*" in deposito_de(ruta):
            return FRENA
    return PASA
```

`borrado`:

```python
    if cambio["type"] in CON_DATOS and "delete" in acciones(cambio):
        return FRENA
    return PASA
```

`decidir`:

```python
    if FRENA in resultados:
        return FRENA
    if NO_SE_SABE in resultados:
        return NO_SE_SABE
    return PASA
```

La salida:

```text
1-carteles: frena
  no-op           nube_deposito.catalogo
  create          nube_deposito.carteles             almacenamiento: frena
2-etiqueta: frena
  no-op           nube_deposito.catalogo
  update          nube_deposito.copias
  update          nube_politica.asistente            comodin: frena
  no-op           nube_politica.publicador
3-nombre: frena
  delete, create  nube_base.prestamos                borrado: frena
  no-op           nube_deposito.copias
4-fotos: pasa
  update          nube_politica.publicador
  delete          nube_regla_entrada.prueba
  no-op           nube_regla_entrada.sitio
5-sucursal: no se puede saber todavía
  create          nube_direccion.sucursal            ninguna regla mira este tipo
  no-op           nube_regla_entrada.administracion
  create          nube_regla_entrada.sucursal        puerto: no se puede saber todavía
```

**«Ninguna regla mira este tipo»** no es una falla ni una aprobación: nadie decidió nada sobre las direcciones. Lo mira una persona. Si va a volver a aparecer, conviene decidir y escribir una regla.

## 5. Las pruebas

Estos son de `puerto`. Entre los dos primeros cambia solo el origen:

```json
{ "regla": "puerto", "espero": "frena", "type": "nube_regla_entrada", "actions": ["create"],
  "after": { "puerto_desde": 20, "puerto_hasta": 30, "origen": "0.0.0.0/0" } }
{ "regla": "puerto", "espero": "pasa", "type": "nube_regla_entrada", "actions": ["create"],
  "after": { "puerto_desde": 20, "puerto_hasta": 30, "origen": "203.0.113.10/32" } }
{ "regla": "puerto", "espero": "no se puede saber todavía", "type": "nube_regla_entrada", "actions": ["create"],
  "after": { "puerto_desde": 20, "puerto_hasta": 30 }, "after_unknown": { "origen": true } }
```

En `comodin`, `calafate-*/*` frena y `calafate-copias/*` pasa. En `borrado`, una base con `["create", "delete"]` frena y la misma con `["update"]` pasa. Hay muchos otros pares buenos. En el archivo, los casos van separados por comas. La lista completa está en `solucion/mis_pruebas.json`, en el laboratorio.

**Con `puerto` rota**, que siempre frena, los casos de `puerto` dan esto:

```text
bien   3. puerto: esperabas «frena» y contestó «frena»
FALLA  4. puerto: esperabas «pasa» y contestó «frena»
FALLA  5. puerto: esperabas «no se puede saber todavía» y contestó «frena»
```

El que tenía que frenar sigue bien. Con ese solo, la regla rota parecería buena: no se vería que también frena los cambios que hacen falta.

## 6. El cuaderno

```text
nube_base.prestamos, copias_dias: el estado dice 7 y hay 30
nube_base.prestamos, clave_inicial: el proveedor no lo muestra, no se compara
Diferencias: 1
```

**Se escribe.** D5 dice 30 días, y es anterior al cambio: Nahuel cumplió la decisión, y lo que faltó es pasarla a los archivos. Deshacerlo dejaría la base con menos copias que las decididas.

**Si nadie hace nada**, el próximo plan propone un `update` que baja `copias_dias` de 30 a 7. **Ninguna de las cuatro reglas lo frena**: miran depósitos públicos, puertos, comodines y borrados. Se ve leyendo `before` y `after`. Si importa que no baje, D5 merece su propia regla.

**Los cinco planes** son anteriores al cambio. El único que pasó es el 4, y antes de aplicarlo se pide otra vez y se lee de nuevo.

**La contraseña** es `tres-gatos-en-el-faro-1912`.

- **La leen «entrega» y «copias»**, porque sus políticas permiten `leer` sobre `calafate-estado/*`. También Nahuel. «medidor» solo tiene `listar`: ve que el archivo existe, y no su contenido.
- **Está también en `planes/3-nombre.json`**, en `before` y en `after`. `before_sensitive` avisa que es sensible, y no la tapa. Quien recibió el plan para revisarlo también la tiene, y vos sos una de esas personas.
- **Con el plan 2, también «asistente»**: contesta preguntas de cualquiera, y habría podido abrir el estado.
- **Dos cosas:** cambiarla, porque ya estuvo a la vista, y achicar quién lee el estado. ¿«copias» necesita leerlo? Si hace falta copiarlo, la copia es tan sensible como el original. Falta saber además quién abrió esos archivos.

## 7. El planetario

**«La nueva se crea antes, así que las reservas no se pierden».** La primera mitad se sostiene: el orden es `["create", "delete"]` (P1). La segunda no: la nueva empieza vacía, y nada en el plan pasa los datos.

**«No hay nada raro: achica el acceso».** Es cierto que lo achica. Pero `before` dice `0.0.0.0/0`: ahora mismo el 3389 está abierto a todo internet, desde ayer a la noche y sin pedido (P3). El plan lo muestra porque va a deshacer ese cambio.

**La decisión: el plan frena, por D4.** La regla de `cupula` pasa D2, porque lo que queda es una sola dirección. `afiches` también pasa.

**Hoy, en este orden:**

1. **Cerrar `cupula`.** Es lo único que está abierto ahora. Los archivos ya dicen lo correcto, así que va un plan que traiga solo eso, sin la base. No espera a la mudanza.
2. **Cambiar la contraseña de la base**, que tuvieron tres personas y sigue en uso, y pedirles que borren el archivo. Borrarlo no reemplaza cambiarla.
3. **Preguntarle a quien usa `turno`** para qué abrió la regla, y mirar qué entró por ahí.
4. **Rehacer la mudanza:** copia probada, base nueva, pasar los datos, comprobar que las reservas están, y borrar la vieja en un cambio aparte.

Cambiar primero la contraseña también se defiende, si explicás por qué te preocupa más. Dejar las dos para después de la mudanza, no.

**Lo que no se puede saber:** si alguien entró por el 3389 desde anoche; si fue la persona dueña de `turno` u otra con su cuenta; quién más vio el archivo del correo; y si hay una copia de la base que se pueda recuperar.
