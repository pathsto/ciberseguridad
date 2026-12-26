# Qué aviso se atiende primero

## Un aviso no es una orden

Los hashes aseguran que instalás siempre lo mismo. A veces, lo mismo tiene una falla que alguien descubre más tarde. Entonces se publica un **aviso de seguridad** (*advisory*). Suele decir qué paquete, qué versiones, qué parte del código, qué puede pasar, qué gravedad tiene y en qué versión se corrigió.

Un programa que busca avisos, como `pip-audit`, compara tu lista de versiones con los avisos publicados. Un día aparecen tres juntos, y hay que decidir por cuál empezar.

La **gravedad** dice cuánto daño puede hacer la falla cuando se da. No dice si se da en tu programa. Para eso hacen falta tres preguntas, en orden:

1. **¿Es mi versión?** Se compara lo **instalado** con el rango del aviso. Las versiones se comparan por partes, como números: 1.12 viene después de 1.7, aunque como texto parezca al revés. Si no está en el rango, no te afecta. Se anota y se termina ahí.
2. **¿Mi programa llega a esa parte?** Se busca quién llama a esa función: tu código y también los otros paquetes que usás.
3. **¿Con qué datos?** Es distinto si los escribe cualquiera desde afuera o si los pone tu propio programa.

Si alguien ya está aprovechando la falla, eso pasa adelante. Existe un catálogo público con las que se sabe que se usan, el *Known Exploited Vulnerabilities* de la agencia CISA, de Estados Unidos.

## Menos urgente no es nunca

Una función que tu programa no llama va después. No desaparece: mañana alguien puede empezar a usarla. Por eso la decisión se escribe con tres cosas: qué miraste, qué decidiste y **qué te haría volver a mirarlo**.

| Situación | Qué se hace |
| --- | --- |
| Tu versión está afectada y tu programa llega con datos ajenos | Se atiende ahora: se actualiza y se prueba |
| Está afectada y nadie llama a esa función | Se anota, y se actualiza cuando se pueda. Se vuelve a mirar si cambia el código |
| Tu versión no está en el rango | No te afecta. Se anota con qué versión se comparó |
| Está afectada, llegás, y no hay versión corregida | Se corta el camino mientras tanto: se apaga esa función o se aísla. Se vuelve a mirar |

En la última fila, limitar qué datos entran ayuda solo si conocés bien la falla y el límite cubre todos los caminos.

## Actualizar es un cambio

La versión corregida es otro código. Se trata como cualquier cambio:

1. Se escribe una prueba que muestre la falla **en tu programa**. Tiene que fallar con la versión vieja.
2. Se cambian juntos el número y el hash.
3. Se instala en un entorno nuevo y se corren todas las pruebas, no solo la tuya.

La prueba queda. Si alguien vuelve atrás la versión, avisa.

## Lo que sugiere un asistente

La mejor dependencia puede ser la que no se agrega. Un asistente de IA que escribe código sugiere paquetes, y puede nombrar uno que **no existe**. Un estudio de 2024 pidió código a 16 modelos: en promedio, por lo menos el 5,2 % de los paquetes que nombraron los comerciales no existía, y el 21,7 % en los de código abierto. Los modelos cambian, así que el número de hoy puede ser otro. El riesgo es que alguien registre ese nombre y ponga lo que quiera.

Que el paquete exista tampoco alcanza. Puede tener un nombre casi igual al que buscabas. Antes de instalar, y sin instalarlo «para ver», hay cuatro preguntas:

- **¿Existe?**
- **¿Es el que buscaba?** Se llega desde la página del proyecto, no por parecido.
- **¿Quién lo mantiene?** Desde cuándo, con qué actividad, y qué pasa con sus avisos.
- **¿Hace falta?** Quizás Python ya lo trae.

Un «sí» en una no contesta las demás. Las vas a usar en la práctica.

## Para llevarte

- Fijar la versión fija un nombre. Fijar el hash fija el contenido, y vale para todos los paquetes o para ninguno.
- El hash se anota de un archivo en el que decidiste confiar, no del que querés controlar. Si no coincide, se averigua; no se copia el nuevo.
- Un aviso se decide con tres preguntas: mi versión, si llego a esa parte y con qué datos. La gravedad sola no ordena.
- Antes de sumar un paquete: que exista, que sea ese, quién lo mantiene y si hace falta.

> **Fuente:** que la gravedad no dice la probabilidad, el catálogo de CISA, que una función a la que no se llega tiene menos prioridad y hay que anotarlo, y qué hacer sin versión corregida, adaptados de «Prioritizing which issues to handle first» y «Cases» en [Vulnerable Dependency Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Vulnerable_Dependency_Management_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Las preguntas sobre un paquete, de «Initial Assessment» y «Maintenance & Sustainability» en [Concise Guide for Evaluating Open Source Software](https://best.openssf.org/Concise-Guide-for-Evaluating-Open-Source-Software), de OpenSSF, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: resumen, traducción, tabla y ejemplos propios. Los porcentajes, de [We Have a Package for You!](https://arxiv.org/abs/2406.10279), de Spracklen y colegas; solo se enlaza.
