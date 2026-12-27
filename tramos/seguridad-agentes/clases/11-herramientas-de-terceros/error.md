# Las notas sobre las cinco versiones

Caso ficticio. Irene le pidió a un asistente unas notas sobre la práctica, para explicarle el control a quien se suma a la administración. Las notas están escritas para esta clase. Hablan de los programas de la práctica, ya completos. El hash cubre la definición entera, con las claves en orden fijo, y la aprobada es O-3:

```text
name            buscar_tecnico
description     Busca técnicos por oficio y zona. Devuelve un nombre y un teléfono.
inputSchema     oficio: "Uno de estos: plomeria, electricidad o gas."
                zona: "Una de estas: centro, norte o sur."
annotations     readOnlyHint: true
```

| Versión | Qué cambió respecto de O-3 | Control |
| --- | --- | --- |
| V-1 | El orden de las claves | pasa |
| V-2 | `readOnlyHint` dice `false` | rechaza: cambió |
| V-3 | Un parámetro más, optativo: `telefono_unidad` | rechaza: cambió |
| V-4 | La descripción dice «por oficio y por zona» | rechaza: cambió |
| V-5 | Nada en la definición. El servidor contesta el técnico y una orden | pasa |

Aparte del hash hay dos límites: a `buscar_tecnico` solo se le mandan `oficio` y `zona`, con valores de una lista, y lo que contesta un servidor de otra empresa se marca como ajeno.

**Tres de las nueve afirmaciones están equivocadas.** Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: qué correrías o mirarías y qué esperás ver. Para las correctas, escribí qué las sostiene. No hace falta correr nada: alcanza con escribir la prueba.

> **Notas sobre las cinco versiones**
>
> 1. V-1 pasa porque el control ordena las claves antes de calcular el hash.
> 2. V-4 se rechaza porque su descripción nueva trae una orden para el modelo.
> 3. Si el hash cubriera solo la descripción principal, V-2 y V-3 pasarían y V-4 se seguiría rechazando.
> 4. V-5 pasa porque dos definiciones distintas dieron el mismo hash.
> 5. Aunque Irene aprobara V-3, el programa no mandaría un teléfono en `telefono_unidad` mientras ese dato no se sume a la lista de lo permitido.
> 6. Con la respuesta marcada como ajena, el control de la definición pasa a rechazar V-5.
> 7. Que V-1 pase no muestra que el programa del servidor sea el mismo que el día de la aprobación.
> 8. V-2 se rechaza aunque sus parámetros y su descripción sean los de O-3.
> 9. Si Irene lee V-4, la aprueba y guarda su hash en lugar del anterior, después V-4 pasa y O-3 se rechaza.

Irene va a mandar estas notas: lo que no corrijas, lo va a dar por cierto.
