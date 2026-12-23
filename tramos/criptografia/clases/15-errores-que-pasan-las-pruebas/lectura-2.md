# Primero, verla fallar

## Una prueba que nunca falló

Escribís una prueba y pasa. Puede ser porque el programa está bien, o porque la prueba no mira lo que creés. Las dos cosas se ven iguales.

Para distinguirlas hay un orden:

1. **Escribí la prueba** antes de corregir.
2. **Corréla y mirá que falle.** Si pasa, no muestra la falla que buscabas.
3. **Corregí** una sola cosa.
4. **Corréla otra vez.** Ahora tiene que pasar, y las demás no tienen que empeorar.

El paso 2 es la prueba de tu prueba.

## Un caso resuelto: el nonce

Un **nonce** es un valor que acompaña a cada cifrado. No es secreto, pero con la misma clave no se puede repetir para otro texto. Con AES-GCM, si se repite, quien tiene las dos copias y conoce un texto puede leer el otro, y además puede llegar a fabricar copias falsas que abren.

El programa del taller dice:

```python
# 12 bytes: el tamaño de nonce que se recomienda para AES-GCM.
NONCE = b"campanas-001"
```

El comentario es cierto. El tamaño está bien; el problema es que hay uno solo.

**La prueba.** Si cifro dos veces, los nonces tienen que ser distintos:

```python
def prueba_nonce_distinto():
    una = copias.cifrar(CLAVE, "colada 41", FECHA)
    otra = copias.cifrar(CLAVE, "colada 41", FECHA)
    assert una["nonce"] != otra["nonce"]
```

**Hoy** falla, y eso es lo que buscaba:

```text
FALLA  prueba_nonce_distinto - AssertionError()
```

**El arreglo.** Pedirle 12 bytes al azar al sistema en cada cifrado, adentro de `cifrar`:

```python
nonce = os.urandom(12)
```

**Después** pasa. ¿Y si alguien escribe `NONCE = os.urandom(12)` arriba de todo, donde estaba el otro? Se elige una vez, cuando arranca el programa, y lo usan todos los cifrados. La prueba lo nota, porque cifra dos veces en la misma corrida.

## Rechazó, pero ¿por qué?

En los casos de rechazo hay una trampa. Esta prueba pasa:

```python
def prueba_copia_alterada():
    copia = copias.cifrar(CLAVE, "colada 41", FECHA)
    # … acá cambia un byte de la copia …
    assert se_rechaza(copias.abrir, copia, FECHA)
```

`se_rechaza` corre la función y dice si terminó en un error. Y terminó en un error: a `abrir` le faltó recibir la clave. El programa ni miró la copia. Pasaría igual con una copia sana.

La defensa es un **control**: el mismo pedido, con la copia intacta, tiene que abrir. Entre el control y el caso de rechazo cambia **una sola cosa**. Así, si uno abre y el otro no, la causa es esa.

El control frena además a otro programa malo: uno que rechaza todo.

## Para completar

La primera fila está resuelta. Completá las otras:

| Lo que tiene que rechazar | El control | Lo único que cambia |
| --- | --- | --- |
| Una copia con un byte cambiado | La misma copia sin tocar, que abre | Un byte |
| Una copia abierta con otra clave | … | … |
| La copia del día 3 puesta en el lugar de la del día 4 | … | … |

En la última, el programa pasa la fecha como **dato asociado**: no se cifra, pero entra en la comprobación. Si al abrir se pide otra fecha, tiene que rechazar.

> **Fuente:** que no se puede repetir un nonce con la misma clave, de [Authenticated encryption](https://cryptography.io/en/stable/hazmat/primitives/aead/), de la biblioteca cryptography; solo se enlaza. Qué se pierde en GCM al repetirlo, del apéndice A de la [SP 800-38D](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-38d.pdf), de Morris Dworkin (NIST), [dominio público en EE. UU.](https://www.nist.gov/open/license#techpubs), con paráfrasis en español. Las pruebas y el caso son propios, y la salida es del laboratorio de esta clase.
