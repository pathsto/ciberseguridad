# El informe del gimnasio

## Diez afirmaciones (20 min)

**Caso ficticio.** El gimnasio Remo quiere saber cómo alguien podría **tener, sin permiso, la lista completa de socios con sus teléfonos**. Este es el árbol:

| Nodo | Tipo |
|---|---|
| **Tener la lista completa con teléfonos, sin permiso** | OR |
| **1** Sacarla de la computadora de recepción | AND |
| 1.1 Quedarse a solas con la computadora | hoja |
| 1.2 Encontrarla sin bloquear | hoja |
| **2** Entrar a la copia en la nube | AND |
| 2.1 Conseguir la contraseña de la dueña | hoja |
| 2.2 Que no pida un segundo paso | hoja |
| **3** Conseguirla en papel | OR |
| 3.1 Sacar la hoja de la cartelera | hoja |
| 3.2 Sacar de la basura la hoja vieja | hoja |
| **4** Pedirla por teléfono con el nombre de un profesor | hoja |

Y estas son las constancias:

- **A.** La recepción nunca queda sola mientras el gimnasio está abierto. Se controló en las últimas dos semanas. Cuando cierra, la computadora se guarda en una caja fuerte hasta que vuelve a abrir.
- **B.** La computadora de recepción no se bloquea.
- **C.** La nube pide un segundo paso. Se probó el lunes desde otra computadora y sin ese paso no deja entrar.
- **D.** No consta si la dueña usa su contraseña en otros sitios.
- **E.** La hoja de la cartelera tiene nombres y horarios. La hoja vieja se tira entera cada viernes y tiene nombres y teléfonos de todos.
- **F.** No consta qué contesta recepción cuando un profesor pide la lista por teléfono.

El informe tiene **cuatro errores**:

1. La rama 1 está cortada, aunque la computadora quede sin bloquear.
2. La rama 2 queda como «no consta», porque no se sabe si la dueña repite su contraseña.
3. La rama 3 es posible, por la hoja que se tira los viernes.
4. La rama 4 queda como «no consta» hasta saber qué contesta recepción.
5. La raíz es posible, aunque una sola de sus cuatro ramas lo sea.
6. El bloqueo automático de la computadora cortaría un camino que hoy está entero.
7. Romper cada hoja vieja antes de tirarla, y comprobarlo, cortaría la rama 3.
8. Con las hojas rotas, y sin otros cambios, la raíz quedaría cortada.
9. Si la lista ya se filtró, el árbol muestra que salió por la basura.
10. Si la nube dejara de pedir el segundo paso, habría que volver a calcular la rama 2.

Antes de ver la referencia, elegí los cuatro números. Para cada uno escribí la constancia o la regla que lo refuta, la frase corregida y qué decisión equivocada saldría de creerlo. Después defendé dos afirmaciones que dejarías como están.
