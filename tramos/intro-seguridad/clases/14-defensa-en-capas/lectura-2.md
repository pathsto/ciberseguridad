# Qué cae junto

## Las fotos de Contraluz (10 min)

Contar controles no alcanza. Dos que fallan por la misma causa **cuentan como uno** frente a esa causa. La pregunta es: **¿qué única cosa, si falla, deja caer a los dos?**

**Caso ficticio.** Contraluz es un estudio de fotografía. Las fotos están en la computadora de la oficina. Para cuidarlas, la dueña tiene:

- **un disco** con una copia, siempre enchufado a esa computadora;
- **una carpeta en internet**, que repite sola cada cambio: si una foto se borra en la computadora, se borra también ahí;
- **un aviso** por correo si se borran muchas fotos juntas. Ese correo se lee solo en esa computadora.

Parecen tres capas. Probemos con dos causas:

| Causa | Qué cae | Qué queda |
|---|---|---|
| Se llevan la computadora con lo que tiene enchufado | Las fotos, el disco y el lugar donde se lee el aviso | La carpeta en internet |
| Alguien borra las fotos y la copia desde la cuenta de la dueña | Las fotos, el disco y la carpeta, que repite el borrado. El aviso llega, pero quien usa su cuenta y su computadora puede borrarlo antes de que ella lo lea | Nada con lo que se pueda contar |

Ninguna de las dos deja tres capas en pie. Para encontrar causas comunes, buscá tres cosas repetidas: **el mismo lugar, la misma cuenta o la misma persona**.

En La Cadena pasa con Marta: su cuenta es la única que borra y ella es quien compara. Si el borrado sale de ella, por error o a propósito, las dos defensas dependen de la misma persona.

**Completá una razón.** La dueña quiere comprar un segundo disco y dejarlo enchufado al lado del primero. Terminá esta frase en tu hoja: «Si el primer disco se rompe, el segundo ayuda. Si se llevan la computadora con todo lo enchufado, no suma, porque…».

### Más no siempre es mejor

Cada capa hay que mantenerla, probarla y mirarla. Un aviso que suena veinte veces por día puede terminar sin que nadie lo lea. Antes de agregar, preguntá qué causa cubre que hoy no cubre nadie. Lo primero que conviene arreglar es **el lugar donde una sola falla deja caer todo**.

### Que caiga menos

La otra forma de trabajar es que cada falla alcance menos. El **privilegio mínimo** (*least privilege*) dice: cada persona y cada programa tiene solo el permiso que su tarea necesita. Se revisa con tres preguntas:

- **¿Qué puede hacer?** Ver, agregar, cambiar, borrar.
- **¿Sobre qué?** Todo, o una parte.
- **¿Hasta cuándo?** Cuando la tarea termina, el permiso también.

En Contraluz, un ayudante sube fotos durante el verano y usa la cuenta de la dueña. Con una cuenta propia que suba y vea fotos, sin borrar, y que se cierre en marzo, hace el mismo trabajo. Si esa contraseña llega a otras manos, el álbum se puede mirar, pero no borrar.

El permiso se comprueba **de los dos lados**. Primero se intenta algo que ya no tiene que poder: borrar una foto de prueba. Después, algo que tiene que seguir andando: subir otra. Si falla lo segundo, sacaste de más, y es fácil que alguien vuelva a pedir la cuenta de la dueña.

> **Fuentes:** adaptado de [SP 800-160 Vol. 1 Rev. 1](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-160v1r1.pdf), del NIST (2022), en inglés, sin copyright en EE. UU.: apéndice E, «Defense In Depth», «Diversity», «Least Privilege» y «Redundancy». De ahí salen no depender de una sola defensa, que lo repetido puede fallar por una misma causa y que la variedad puede costar más de lo que da. El límite de tiempo del permiso está adaptado de [Principios de seguridad](https://devguide.owasp.org/es/02-foundations/03-security-principles/), y probar que los permisos se cumplen, de [Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html), en inglés; las dos de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: traducción, síntesis, las tres causas para buscar, las tres preguntas y el caso, que son propios.
