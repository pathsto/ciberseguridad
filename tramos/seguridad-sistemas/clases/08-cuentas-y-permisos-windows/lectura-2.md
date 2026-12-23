# La lista se recorre hasta que algo la corta (8 min)

El recorrido termina de tres maneras:

1. **Una entrada niega** algo de lo que todavía falta conceder: negado.
2. **Ya no falta nada**: permitido. Lo pedido puede salir de una entrada o juntarse entre varias.
3. **Se acaba la lista** y todavía falta algo: negado, aunque ninguna entrada diga `(DENY)`.

El tercer final se llama **negación implícita**. No la definió ninguna entrada: faltó una que alcanzara.

La página de Microsoft dice que corta una negación de «cualquiera de los permisos pedidos». La especificación, más precisa, lleva una cuenta de lo que falta y compara cada negación con esa cuenta. Negar algo que una entrada anterior ya concedió no cambia nada.

## Un caso resuelto: la cuenta de lo que falta

Mismo taller ficticio, otro listado de ejemplo:

```text
C:\Taller> icacls tarifas.txt
1  tarifas.txt BUILTIN\Users:(R)
2              FUELLE\Taller:(M)
```

Nélida, la dueña, está en `Users` y en `Taller`. Celeste lleva las cuentas y está solo en `Users`. Las dos abren `tarifas.txt` con un editor que pide leer y cambiar: `RD`, `WD` y `AD`.

| | A Nélida le falta | A Celeste le falta |
| --- | --- | --- |
| Antes de empezar | `RD`, `WD`, `AD` | `RD`, `WD`, `AD` |
| Después de la 1 | `WD`, `AD` | `WD`, `AD` |
| Después de la 2 | nada | `WD`, `AD` (no está en `Taller`) |
| Resultado | permitido por la 2 | negado, por ninguna entrada |

A Celeste no se le abre «a medias». El pedido era uno solo y se niega entero. Con un programa que pidiera nada más que `RD`, la entrada 1 le alcanzaba.

Comparalo con Linux, donde se elige **una sola** clase (dueña, grupo o las demás) y no se suma con otra. Acá cuentan todas las entradas de tu cuenta y de tus grupos, en orden.

## Por qué el orden no es cualquiera

Las herramientas de Windows acomodan la lista así:

1. negaciones puestas en ese archivo;
2. permisos puestos en ese archivo;
3. negaciones heredadas de la carpeta;
4. permisos heredados de la carpeta.

`icacls` marca las heredadas con `(I)`. Con este orden, una negación puesta en el archivo gana siempre. Una heredada, no: un permiso puesto en el archivo queda antes.

El orden es una convención, no una garantía. Un programa puede escribir la lista de otra forma, y el sistema la recorre como está. `icacls <archivo> /verify` busca listas mal ordenadas.

## Vacía no es lo mismo que ausente

- Una lista **vacía** no concede nada: todos los pedidos se niegan por el tercer final.
- Un archivo **sin lista** no tiene reglas que mirar: se le permite todo a cualquiera.

## Completalo vos

En papel, sin seguir leyendo. Ramiro está en `Taller` y en `Aprendices`:

```text
C:\Taller> icacls repuestos.txt
1  repuestos.txt FUELLE\ramiro:(R)
2                FUELLE\Aprendices:(I)(DENY)(RD,WD,AD)
3                FUELLE\Taller:(I)(M)
```

- Si pide leer: después de la 1 le falta ______. Resultado: ______, por la entrada ______.
- Si pide leer y cambiar: después de la 1 le falta ______. La 2 ______. Resultado: ______.

Va al chequeo.

> **Fuente:** los tres finales y el orden, adaptados de [How AccessCheck Works](https://learn.microsoft.com/en-us/windows/win32/secauthz/how-dacls-control-access-to-an-object) y [Order of ACEs in a DACL](https://learn.microsoft.com/en-us/windows/win32/secauthz/order-of-aces-in-a-dacl); la lista vacía y la ausente, de [Null DACLs and Empty DACLs](https://learn.microsoft.com/en-us/windows/win32/secauthz/null-dacls-and-empty-dacls); `(I)` y `/verify`, de [icacls](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/icacls). Son de Microsoft, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: resumen en español, casos y listados propios. La cuenta de lo que falta sale del §2.5.3.2 de [MS-DTYP](https://learn.microsoft.com/en-us/openspecs/windows_protocols/ms-dtyp/4f1bbcbb-814a-4c70-a11e-2a5b8779a6f9), solo como referencia.
