Va en el mismo orden que la consigna: podés leer una parte y corregir antes de pasar a la siguiente. Si usás un asistente, también sirve para revisar lo que te conteste.

Si no podés correr Python, seguí en papel cada prueba y cada versión.

## 1. Qué quedó expuesto

| Receta | ¿Se puede leer hoy con lo del disco? | Qué se hace |
| --- | --- | --- |
| `cobalto` | **Sí.** La privada de `m1` abre el sobre, y esa clave de datos abre la caja. Los dos estaban en la copia | Clave de datos y caja nuevas, con sobre nuevo |
| `ambar` | **Sí.** Su clave de datos estaba en el registro del agente, y su caja en la copia. No hace falta ninguna maestra | Clave de datos y caja nuevas, con sobre nuevo |
| `celadon` | **No.** Tienen caja y sobre, y les falta la privada de `m2` | Alcanza con un sobre nuevo |
| `musgo` | **No.** Tienen la privada de `m1`, y les faltan el sobre y la caja, que son de después | Alcanza con un sobre nuevo. Hace falta: el de hoy se abre con `m1` |
| `perla` | **Sí,** como `cobalto` | Se toma la ficha de la copia de la oficina, se comprueba que abre y se pasa con clave de datos y caja nuevas |

El dato que más se pasa por alto es el de `ambar`: su maestra no estaba en el disco, y quedó expuesta igual. Poner clave y caja nuevas también en `celadon` y `musgo` es más trabajo y no está mal, si dijiste que hoy no se pueden leer con lo del disco.

**El orden:**

1. Hacer `m3` y dejar de guardar con `m1` y con `m2`.
2. Recuperar `perla` de la copia de la oficina, abriéndola con `m1`.
3. Pasar todas a `m3`, con `cobalto`, `ambar` y `perla` como expuestas. Se hace sobre una copia del depósito y del llavero, porque `cambiar` ya retira las maestras viejas del llavero que recibe.
4. Comprobar que las cinco abren y que ninguna ficha nombra `m1` ni `m2`.
5. Hacer una copia de respaldo nueva. Las viejas necesitan las maestras viejas.
6. Borrar `m1`, y también `m2`.

Si `perla` no se recupera antes, `m1` se queda hasta que se recupere: sin ella, la copia de la oficina no abre.

**Lo que no se arregla.** Quien tiene el disco puede leer `cobalto`, `ambar` y `perla`. La copia robada no cambia porque cambie la carpeta. Hay que darlas por leídas y decidir con eso.

**El objetivo 1 queda en «logrado»** si coinciden las cinco con su razón, si `perla` se recupera antes de borrar `m1`, si `m1` se borra al final, cuando ninguna ficha la nombra y todas abren con la nueva, y si dijiste que las tres se dan por leídas.

## 2. Los algoritmos

| Uso | Decisión | El dato |
| --- | --- | --- |
| A. RSA-2048 en los sobres | **Reemplazar ya** | Clave pública anterior a la poscuántica, y el secreto dura hasta 2050 |
| B. AES-256-GCM en las cajas | **Dejar anotado** | No es clave pública |
| C. ECDSA en el catálogo | **Planificar** | Clave pública anterior, y no guarda ningún secreto: firma |
| D. X25519MLKEM768 | **Dejar anotado** | Ya combina la curva con un algoritmo poscuántico |
| E. X25519 en los turnos | **Planificar** | Clave pública anterior, y el secreto dura un mes |
| F. HMAC en los pedidos | **Dejar anotado** | No es clave pública |
| G. El horno nuevo | **Averiguar** | «Conexión cifrada» no dice con qué. Mientras tanto, conviene no mandarle recetas |

**Al que habla de AES-256** le falta ver que la clave de cada caja está en un sobre RSA. Quien abra el sobre abre la caja, y no necesita romper AES.

**Los sobres del disco robado** siguen con RSA. Cambiar los del depósito protege las copias que se hagan desde ahora. `celadon` no se puede leer hoy, y esa copia queda guardada a la espera de que RSA se pueda romper.

**El objetivo 2 queda en «logrado»** si coinciden las siete, cada una con su dato, y las dos respuestas.

## 3. El programa

Las fallas del recibido:

| Falla | Requisito | Qué se pierde o qué queda abierto |
| --- | --- | --- |
| Deja la misma clave de datos en las expuestas | 3 | Quien ya la tiene abre la caja del depósito, con cualquier maestra |
| Pone la maestra nueva en la ficha dañada | 4 | La ficha miente: al arreglar el sobre, se prueba con la clave que no es |
| Borra todas las maestras viejas | 5 | Lo dañado no se recupera más, aunque haya una copia sana |
| Devuelve siempre `[]`, y el `except` calla | 4 | Nadie se entera |
| No abre la caja | 4 | Una caja dañada pasa como buena |

El comentario «la maestra nueva no la tiene nadie más» es cierto y no alcanza. Quien tiene la clave de datos no necesita ninguna maestra.

Una función que cumple. El `import` de arriba suma `NoAbre`:

```python
def cambiar(deposito, llavero, nueva, expuestas):
    pendientes = []
    for nombre, ficha in deposito.items():
        try:
            clave = desenvolver(llavero[ficha["maestra"]], ficha["sobre"], nombre)
            texto = descifrar(clave, ficha["caja"], nombre)
        except (NoAbre, KeyError):
            pendientes.append(nombre)
            continue
        if nombre in expuestas:
            clave = nueva_clave()
            ficha["caja"] = cifrar(clave, texto, nombre)
        ficha["sobre"] = envolver(llavero[nueva], clave, nombre)
        ficha["maestra"] = nueva
    en_uso = {ficha["maestra"] for ficha in deposito.values()}
    for vieja in list(llavero):
        if vieja != nueva and vieja not in en_uso:
            del llavero[vieja]
    return pendientes
```

Renovar la clave de datos de todas también cumple. En un depósito de verdad falta algo que esta función no hace: escribir la ficha entera de una vez, para que un corte de luz no deje la caja nueva con el sobre viejo.

**El objetivo 3 queda en «logrado»** si nombraste las cuatro primeras fallas, con qué se pierde o qué queda abierto, y si tu función pasa las pruebas de la parte 4.

## 4. Las pruebas

```python
def prueba_maestra_nueva():
    deposito, llavero = armar()
    vieja, sobre = llavero["m1"], deposito["teja"]["sobre"]
    assert not no_abre(desenvolver, vieja, sobre, "teja")
    assert cambiar.cambiar(deposito, llavero, "m3", {"teja"}) == []
    assert no_abre(desenvolver, vieja, deposito["teja"]["sobre"], "teja")
    assert {ficha["maestra"] for ficha in deposito.values()} == {"m3"}
    assert list(llavero) == ["m3"]


def prueba_expuesta():
    deposito, llavero = armar()
    clave = desenvolver(llavero["m1"], deposito["teja"]["sobre"], "teja")
    assert not no_abre(descifrar, clave, deposito["teja"]["caja"], "teja")
    cambiar.cambiar(deposito, llavero, "m3", {"teja"})
    assert no_abre(descifrar, clave, deposito["teja"]["caja"], "teja")
    assert cambiar.abrir(deposito, llavero, "teja") == "Receta de teja"


def con_una_danada(parte):
    deposito, llavero = armar()
    sana = dict(deposito["teja"])
    deposito["teja"][parte] = sana[parte][:-6]
    danada = dict(deposito["teja"])
    assert cambiar.cambiar(deposito, llavero, "m3", set()) == ["teja"]
    assert deposito["teja"] == danada
    assert set(llavero) == {"m1", "m3"}
    for nombre in ("arena", "humo"):
        assert deposito[nombre]["maestra"] == "m3"
        assert cambiar.abrir(deposito, llavero, nombre) == "Receta de " + nombre
    deposito["teja"] = sana
    assert cambiar.cambiar(deposito, llavero, "m3", {"teja"}) == []
    assert cambiar.abrir(deposito, llavero, "teja") == "Receta de teja"
    assert list(llavero) == ["m3"]


def prueba_sobre_danado():
    con_una_danada("sobre")


def prueba_caja_danada():
    con_una_danada("caja")


def prueba_sin_su_maestra():
    deposito, llavero = armar()
    del llavero["m2"]
    antes = dict(deposito["humo"])
    assert cambiar.cambiar(deposito, llavero, "m3", set()) == ["humo"]
    assert deposito["humo"] == antes and deposito["arena"]["maestra"] == "m3"


def prueba_segunda_vez():
    deposito, llavero = armar()
    assert cambiar.cambiar(deposito, llavero, "m3", set()) == []
    clave = desenvolver(llavero["m3"], deposito["teja"]["sobre"], "teja")
    assert not no_abre(descifrar, clave, deposito["teja"]["caja"], "teja")
    deposito["arena"]["caja"] = deposito["arena"]["caja"][:-6]
    assert cambiar.cambiar(deposito, llavero, "m3", {"teja"}) == ["arena"]
    assert no_abre(descifrar, clave, deposito["teja"]["caja"], "teja")
    assert cambiar.abrir(deposito, llavero, "teja") == "Receta de teja"
```

Con el programa recibido, `prueba_maestra_nueva` y la que ya venía pasan. Las otras cinco dan `FALLA`. Con el corregido pasan las siete.

**Para probar tus pruebas,** hacé estos cambios de a uno en la función de la parte 3. Con cada uno, por lo menos una prueba tuya tiene que dar `FALLA`. Volvé a la función correcta antes del siguiente.

| Versión | Cambio | Requisito | Una prueba que la descubre |
| --- | --- | --- | --- |
| 1 | Sacar el bloque `if nombre in expuestas` | 3 | Expuesta |
| 2 | Sacar solo la línea `ficha["caja"] = …` | 1 | Expuesta |
| 3 | En el `except`, agregar `ficha["maestra"] = nueva` | 4 | Sobre dañado |
| 4 | En el `except`, `break` en lugar de `continue` | 4 | Sobre dañado |
| 5 | Al final, `return []` | 4 | Sobre dañado |
| 6 | Bajar la línea `texto = …` adentro del `if nombre in expuestas`, como primera línea | 4 | Caja dañada |
| 7 | Sacar `and vieja not in en_uso` | 5 | Sobre dañado |
| 8 | `pass` en lugar de `del llavero[vieja]` | 5 | Maestra nueva |

La versión 1 merece una pausa: todo abre, la maestra es nueva y la vieja se retiró. Solo la nota una prueba que guarda la clave de datos de antes y la prueba después.

**El objetivo 4 queda en «logrado»** cuando tus pruebas pasan con la función correcta, fallan con la recibida y descubren las ocho, y si cada una que busca que algo no abra muestra también que antes, o con lo correcto, sí abría.

## 5. Cómo seguir

- **Los cuatro objetivos en «logrado»:** el desafío está cumplido. Guardá tu trabajo.
- **Alguno en «todavía no»:** corregí y repetí la parte que corresponde. Si necesitaste copiar la solución, cerrala y escribila de nuevo otro día, sin mirar.
- **Si un asistente te dijo otra cosa,** escribí su depósito como una prueba y correla con los dos programas. Vale lo que dicen los seis requisitos.
- **Si querés verlo con cifrado de verdad,** cambiá `simulador` por `biblioteca` en el `import` de `cambiar.py` y en el de `pruebas.py`. Hace falta `cryptography`, 48.0.1 o posterior. Las pruebas dan lo mismo.

> **Fuente:** el caso, los programas, las versiones y las pruebas son propios. Los resultados salen de correrlos con el simulador en Python 3.14, y con cryptography 51.0.1 y 48.0.1 en Python 3.12. Qué es una clave expuesta y que usar la vieja para abrir lo anterior puede admitirse con límites, del §5.5 de la [SP 800-57 Parte 1](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-57pt1r5.pdf), de Elaine Barker (NIST), en inglés.
