# Cambiar la maestra sin tocar los archivos

## Por qué se cambia una clave

- **Porque se expuso**, o se sospecha.
- **Porque se fue alguien que la tenía.** Puede no haber hecho nada malo: ya no hace falta que la tenga.
- **Porque cumplió su plazo.** Se fija de antemano cuánto tiempo se va a usar cada clave. Cuanto menos tiempo, menos cosas quedan atadas a ella si un día se expone.

El plazo se decide según cuánto se cifra, quién la usa y qué pasa si se filtra. Como referencia, el NIST, el organismo de Estados Unidos que publica normas de criptografía, recomienda no pasar de dos años envolviendo claves nuevas con la misma maestra, cuando son pocas. Sus normas obligan a organismos federales de ese país; para los demás son una guía.

## Los pasos, en orden

Caso ficticio: la misma cooperativa pasa de la maestra `m1` a la `m2`.

1. **Crear** `m2` y guardarla en el llavero. Desde ahora, todo lo nuevo se envuelve con ella.
2. **Rehacer cada ficha.** Abrir la clave de datos con `m1`, envolver **esa misma clave** con `m2` y escribir `m2` como identificador.
3. **Comprobar** que cada archivo abre y que ninguna ficha nombra a `m1`.
4. **Retirar** `m1`: borrarla del llavero y de sus copias.

Mientras dura el paso 2 conviven dos maestras, y el identificador dice cuál usar en cada archivo. Si se borra `m1` antes de terminar, las fichas que faltaban no se abren más.

El paso 4 tiene una trampa. Una **copia de respaldo** de la carpeta, hecha antes del cambio, tiene las fichas viejas. Para restaurarla hace falta `m1`. Antes de borrarla hay que decidir qué pasa con esas copias: rehacer también sus fichas, guardar `m1` aparte y muy cuidada, o aceptar que ya no se van a abrir.

## Qué cambió y qué no

El texto está cifrado con la clave de datos, y esa clave es la misma. Por eso no hace falta abrir ni volver a escribir ninguna caja. Con cientos de archivos grandes, la diferencia es enorme: se reescriben unas líneas por archivo.

Se puede comprobar. Un **hash** como SHA-256 resume un archivo en una huella corta, y con otro contenido da otra huella. Si la huella de la caja es la misma antes y después, la caja no cambió.

Eso mismo marca el límite: **cambiar la maestra no renueva las claves de datos**. Para cambiar la clave de datos de un archivo hay que abrirlo, cifrarlo otra vez con una clave nueva y envolver esa clave.

## Para completar

La primera fila está resuelta. Completá las otras con «cambia» o «queda igual», y la razón:

| Qué se hace | La caja | La ficha |
| --- | --- | --- |
| Rehacer la ficha de `ladera` con `m2` | Queda igual: su clave de datos es la misma | Cambia: otra maestra envuelve la clave |
| Darle a `ladera` otra clave de datos | … | … |
| Borrar `m1` del llavero, cuando ya no la usa nadie | … | … |
| Escribir `m2` en la ficha, a mano, sin rehacer lo envuelto | … | … |

En la última, además, ¿el archivo abre?

> **Fuente:** los motivos para cambiar una clave, marcar cada archivo con el identificador de la suya y conservar la anterior mientras haya copias viejas, de [Cryptographic Storage](https://cheatsheetseries.owasp.org/cheatsheets/Cryptographic_Storage_Cheat_Sheet.html); rehacer lo envuelto antes de destruir la maestra vieja, y que las claves de datos no cambian, de [Key Management](https://cheatsheetseries.owasp.org/cheatsheets/Key_Management_Cheat_Sheet.html), las dos de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Qué se tiene en cuenta para el plazo y los dos años, de los §§5.3 y 5.3.6 (punto 7) de la [SP 800-57 Parte 1](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-57pt1r5.pdf), de Elaine Barker (NIST), [dominio público en EE. UU.](https://www.nist.gov/open/license#techpubs) Cambios: traducción, paráfrasis y ejemplo propio.
