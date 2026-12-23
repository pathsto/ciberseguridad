# Lo esperado sale de una decisión

## Dos maneras de escribir la lista

Caso ficticio. Una fábrica de sombreros tiene un servidor. En junio quedó como querían: tres personas, un servicio y una copia por noche. En diciembre alguien pregunta si sigue igual. Para contestar hace falta algo con qué comparar: una lista de cómo tiene que estar. En inglés se llama *baseline*; acá, **línea de base**.

Hay dos maneras de hacerla:

- **Copiar lo que hay hoy.** Es rápido, y tiene un problema: da por bueno todo lo que encuentra. Si en agosto alguien agregó una cuenta, esa cuenta pasa a ser «lo esperado», y ninguna revisión la va a mostrar nunca.
- **Escribir lo que se decidió.** Se parte de las decisiones y recién después se mira el equipo. La cuenta de agosto aparece el primer día, porque nadie la decidió.

La primera sirve para saber **qué cambió desde hoy**. La segunda, para saber **si el equipo está como tiene que estar**. En esta clase hacés la segunda.

## De dónde salen las decisiones

En este tramo tomaste muchas. La guía de ANSSI las agrupa en tres principios, y cada uno se convierte en filas que se pueden comprobar:

| Principio | Qué pide | Filas que salen de ahí |
| --- | --- | --- |
| Minimización | Evitar la complejidad que no hace falta | Qué cuentas, servicios y tareas existen. Lo demás sobra |
| Mínimo privilegio | Solo los derechos necesarios | Qué puede cada regla de sudo, cada clave, la cuenta de cada servicio |
| Defensa en profundidad | Varias barreras independientes, que además avisan | Que una clave tenga límites **y** la cuenta venza; que el registro se guarde |

El primero tiene una ventaja que se nota acá: cuantas menos piezas, menos filas para revisar.

## Una fila completa

Una fila que sirve para comparar tiene cuatro partes:

1. **Qué cosa.** La clave de Jacinta para entrar por SSH.
2. **Cómo tiene que estar.** Una sola, con esta huella y sin límites.
3. **Por qué.** Entra desde una sola computadora.
4. **Qué queda libre.** El comentario que va al final del renglón.

La cuarta es la que más se olvida. Si no está, cada diferencia obliga a preguntar de nuevo si importa.

## Un caso resuelto

La decisión de la fábrica: «Una copia de los moldes por noche, entre las 0 y las 5. La hora exacta la elige quien mantiene el equipo». ¿Qué se escribe?

1. **La cosa** es el temporizador `copia-moldes.timer`: arranca otro programa a una hora.
2. **Cómo tiene que estar:** habilitado, activo y con una hora dentro de ese rango. Hoy es a las 3:00.
3. **Por qué:** si se pierde el disco, se pierde un día de trabajo y no más.
4. **Qué queda libre:** la hora, dentro del rango.

En diciembre, la comparación muestra 4:15 donde esperaba 3:00. Hay una diferencia y **ninguna decisión rota**. Si en cambio mostrara el temporizador deshabilitado, no habría copia: esa sí la rompe.

Y hay algo que la fila no dice: si la copia de anoche se puede abrir. Un temporizador en hora no prueba que el archivo sirva. Eso se comprueba recuperándolo.

Antes del chequeo, tapá la pantalla y decí de memoria qué cuatro partes tiene una fila.

> **Fuente:** los tres principios, de §§3.1 a 3.3 de [Configuration Recommendations of a GNU/Linux System](https://messervices.cyber.gouv.fr/documents-guides/linux_configuration-en-v2.pdf), de ANSSI, [Licencia Abierta 2.0](https://www.etalab.gouv.fr/licence-ouverte-open-licence/); cambios: traducción, resumen y la columna de filas, que es propia. El caso y las cuatro partes de una fila son propios.
