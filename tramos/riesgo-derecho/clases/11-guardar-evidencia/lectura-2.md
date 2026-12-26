# Qué muestra un hash y qué no (8 min)

Un hash compara **dos momentos**: cuando lo calculaste y cuando lo volvés a calcular. De eso habla, y de nada más.

## Lo de antes queda afuera

Volvamos a la heladería ficticia. Los hechos, en una línea:

| Sábado 7, de noche | Lunes 9, 09:15 | Lunes 9, 09:20 | Jueves 12, 17:00 |
| --- | --- | --- | --- |
| Se corta el frío | Sol baja el registro | Calcula el hash | Lo recalcula y coincide |

La coincidencia cubre desde el lunes a las 09:20 hasta el jueves a las 17:00. No dice si alguien tocó el registro el domingo. Tampoco dice si el programa anotó bien la temperatura. Un archivo con un dato falso también tiene hash, y coincide igual.

Lo de antes se cubre con otra cosa. Por ejemplo, si el programa anota cada cambio que se hace en sus datos, esa lista puede mostrar que nadie los tocó entre el sábado y el lunes. O puede haber una copia que otra empresa guardó esa misma noche.

Dos límites más:

- **El hash no dice qué cambió, ni quién, ni por qué.** Solo dice «no es el mismo contenido». Para ver la diferencia hay que comparar con el original.
- **Mira el contenido, no el nombre ni la fecha del archivo.** Podés cambiarle el nombre y el hash es el mismo. Al copiarlo, la fecha de modificación puede cambiar y el hash no se entera. Si esa fecha importa, anotala.

## Dónde vive la lista

Si alguien puede cambiar un archivo y también la lista, puede dejar todo coincidiendo: cambia el archivo, calcula el hash nuevo y lo escribe encima del anterior. No necesita ninguna clave.

Entonces, la lista sirve contra una persona si hay una copia **donde esa persona no pueda escribir**. La guía del NIST da dos opciones: un soporte que no se pueda volver a escribir, o papel, y en los dos casos guardado en un lugar seguro. También sirve mandársela a alguien que la reciba en un lugar que quien la manda no administra.

Una lista en la misma carpeta no es inútil: descubre una copia que salió mal o un cambio por descuido. Lo que no descubre es a alguien que cambió las dos cosas.

## Completá la razón

**Caso ficticio.** Sol guardó la lista en tres lugares:

| Lugar | Quién puede escribir ahí | ¿Sirve si el cambio lo hizo Leandro? |
| --- | --- | --- |
| El mismo pendrive | Sol y Leandro | No, porque… |
| Una hoja impresa, en un cajón con llave que abre solo Sol | Sol | Sí, porque… |
| Una carpeta compartida de la heladería | Todo el personal | … |

Completá las tres razones en un papel. Después cambiá la pregunta: ¿sirve la hoja impresa si el cambio lo hizo Sol?

> **Fuente:** guardar los hashes en un soporte de solo lectura o de una sola escritura, o impresos, es de [SP 800-86](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-86.pdf), final de §4.2.2, del NIST. Que el nombre se puede cambiar sin cambiar el hash, de la [documentación de Get-FileHash](https://learn.microsoft.com/es-es/powershell/module/microsoft.powershell.utility/get-filehash), de Microsoft. Las dos, solo como enlace. El caso es propio.
