# De la situación a la tarea (8 min)

Nadie avisa «hay un problema en la fila del acceso». Llega algo más confuso: «pasó algo con la máquina». Con cuatro pasos se llega de ahí a una respuesta.

1. **Nombrá la tarea con un verbo.** ¿Qué hay que hacer para que quede arreglado? «Cambiar la clave» es una tarea. «Un problema de la máquina» no.
2. **Buscá su fila en la tabla,** en la columna del servicio.
3. **Mirá qué dice el contrato.** La tabla dice cómo se suele repartir. Si lo que firmaste dice otra cosa, vale lo que firmaste.
4. **Si hay dos tareas, contestá dos veces.**

## «Los dos» no es «a medias»

Hay dos maneras de que una situación les toque a los dos:

- **Son dos tareas, en filas distintas.** Cada una tiene un solo dueño.
- **Es una fila con dos partes.** En la tabla completa de Microsoft, algunas dicen *shared*, compartida. Si tu programa corre en una plataforma administrada, el proveedor mantiene la plataforma, y vos te ocupás del código y de la configuración de tu programa.

En los dos casos, escribí **qué hace cada uno**. «Los dos», sin eso, suele terminar en que no lo hace nadie.

## Un caso para completar

**Caso ficticio.** Un estudio contable contrata una máquina virtual, sin ningún servicio de administración, y un almacenamiento de archivos. En la máquina corre un programa de facturas que instaló el estudio.

En esta clase, el **almacenamiento de archivos** se toma como PaaS: guardás y abrís archivos, y no hay un sistema operativo al que puedas entrar.

| Situación | Tarea | ¿De quién? | Fila |
| --- | --- | --- | --- |
| El programa de facturas todavía tiene la clave que trae de fábrica | Cambiarla | Estudio | Acceso |
| Un corte de luz apagó el centro de datos. Cuando volvió, la máquina virtual arrancó y el programa de facturas no | Que haya luz y equipos andando | Proveedor | Edificio |
| | Que el programa arranque, ahora y la próxima vez | Estudio | No está entre nuestras cuatro. En la tabla completa es «aplicaciones» |
| Sale una corrección para el sistema operativo del almacenamiento | Instalarla | … | … |

Completá la última fila en tu hoja: «Le toca a… porque el almacenamiento se contrata como… y el estudio no tiene cómo…». Para comparar: le toca al proveedor, en la fila del sistema operativo.

## Cuando falta un dato

La tabla dice **a quién** le suele tocar algo. No dice cuánto dura, con cuánto aviso ni si está incluido en lo que pagás. Eso está en el contrato.

Si nadie lo miró, la respuesta correcta no es adivinar: es **escribir la pregunta**. Una pregunta sirve cuando nombra el servicio, el hecho y un dato que se pueda contestar:

- No sirve: «¿Su servicio es confiable?». Cualquier respuesta es un sí.
- Sirve: «Si se corta la máquina virtual, ¿en cuánto tiempo nos avisan y por qué medio?».

La propia página de Microsoft aclara que es una guía: no es una conclusión legal ni cambia lo que dice un contrato. Esta clase tampoco.

> **Fuente:** las áreas compartidas y la aclaración sobre los contratos, adaptadas de [Responsabilidad compartida en la nube](https://learn.microsoft.com/es-es/azure/security/fundamentals/shared-responsibility), de Microsoft, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: paráfrasis y recorte. Los cuatro pasos, las dos maneras de «los dos» y el estudio contable son propios.
