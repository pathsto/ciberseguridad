# Corregir en orden, y no creerle de más (8 min)

Tenés la lista de lo que vuelve atrás. Falta decidir por dónde empezar, cómo saber que quedó bien, y qué no te va a decir el comando.

## Primero, lo que está más al alcance

El orden en que aparecen las diferencias no dice nada. Preguntá: **¿quién llega a qué, hoy, por culpa de esto?**

| Orden | Qué deja | Ejemplo |
| --- | --- | --- |
| 1 | Alguien de afuera llega a datos o puede cambiar algo | Un archivo con nombres, abierto a cualquiera |
| 2 | Alguien de adentro, o un programa, puede más de lo que se decidió | El agente lee las copias |
| 3 | Hoy no abre nada, y agranda el daño de otra falla o borra las pruebas | El registro dejó de anotar; el contenedor corre como root |
| 4 | Se corta un trabajo | Las copias no se podrían restaurar |

Es una guía, y hay casos que la mueven. Un contenedor con el socket de Docker montado puede ir segundo: si la cuenta del contenedor puede usarlo, quien tome el sitio tiene la máquina entera. Un registro apagado puede subir al segundo lugar, si querés que quede escrito lo que pase mientras arreglás el resto. Lo que está abierto a cualquiera se cierra antes: mientras mirás quién entra, siguen entrando. Lo que importa es que cada lugar tenga su motivo, escrito con quién y a qué llega.

Antes de corregir, **guardá el informe de antes**. Cuando cierres la puerta, va a ser lo único que muestre cómo estaba.

## Volver a correr todo

Después de corregir, corré la comprobación entera, y no solo la fila que arreglaste. Un arreglo puede romper otra cosa: cerrás un depósito con una prohibición para todos, y el sitio deja de mostrar el catálogo. Por eso hay filas de los dos lados.

La guía de OWASP propone ir más lejos: no retocar lo que está andando, y armarlo de nuevo desde su descripción. Le dice **infraestructura inmutable**. «No deviation, no changes»: ningún desvío, ningún cambio a mano. No siempre se puede, y la idea sirve igual: lo que vale es lo escrito, y la nube se tiene que poder volver a armar desde ahí.

## Lo que el comando no ve

«0 distintas, 0 sin comprobar» quiere decir algo preciso: cada fila coincide, con estos archivos, hoy. No dice nada de esto:

- **Lo que no tiene fila.** Si se decidió que las personas entren con segundo factor y nadie lo pasó a una fila, se puede apagar sin que el comando avise. Se busca al revés: tomás cada decisión escrita y preguntás qué fila la cuida.
- **Lo que ya pasó.** La configuración muestra cómo está ahora. Si algo estuvo abierto ayer, y si alguien lo aprovechó, lo dice el registro. Y solo si estaba anotando.
- **Lo que hace el proveedor.** Que aplique las reglas como las documenta, que destruya un disco roto, que controle quién entra al edificio. Eso no se mira: se pide, y te llega como un contrato, una respuesta o el informe de un auditor.

Cuando se te escapa un cambio, averiguar por qué vale más que arreglarlo. Si faltaba la fila, sumala y comprobá que ahora avise. Si la fila avisó y la descartaste, lo que falló fue la lectura del pedido, y ahí otra fila no ayuda.

## Un caso para decidir

**Caso ficticio.** Una biblioteca de semillas comprueba su nube y encuentra tres diferencias que nadie pidió. A: el registro no anota las lecturas de la lista de socios. B: la credencial del programa de copias dura 12 horas en lugar de una. C: la lista de socios la puede leer cualquiera. Al terminar de corregir, el comando da todo igual, y alguien escribe: «Nadie de afuera vio la lista».

Anotá en qué orden las corregirías, con el motivo. Después decidí si esa frase se puede escribir, y por cuál la cambiarías.

## Para llevarte

- Lo esperado sale de la decisión, no de lo que hay.
- Tres salidas: igual, distinto, no lo pude comprobar.
- Un pedido vale si está aprobado, vigente, dice eso y no rompe otra cosa.
- Antes de sacar una barrera, preguntá qué estaba tapando.
- Cero diferencias habla de las filas que tenés, hoy.

> **Fuentes:** la infraestructura inmutable y la frase citada, de «Runtime» en [Infrastructure as Code Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Infrastructure_as_Code_Security_Cheat_Sheet.html), de OWASP, en inglés, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen y traducción. Qué queda del lado del proveedor, adaptado de [Responsabilidad compartida en la nube](https://learn.microsoft.com/es-es/azure/security/fundamentals/shared-responsibility), de Microsoft, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: paráfrasis y ejemplos propios. El orden, los límites y la biblioteca son propios.
