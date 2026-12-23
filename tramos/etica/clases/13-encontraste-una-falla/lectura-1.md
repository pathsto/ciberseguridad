# Un aviso que se pueda arreglar

Una **falla** de seguridad, o vulnerabilidad (*vulnerability*), es un error de un programa que alguien puede aprovechar para hacer daño: leer lo que no le toca, cambiarlo o cortarlo. Encontrar una no arregla nada. La arregla quien puede cambiar el programa, y para eso tiene que enterarse y entender.

## A quién

Primero, **a quien puede arreglarla y en privado**: el fabricante, o la persona que mantiene el programa. Cuantos más la conozcan antes del arreglo, más chances hay de que alguien la use.

- Buscá una dirección para fallas: una página de seguridad, un correo como `seguridad@` o un archivo llamado `security.txt` en su sitio.
- Si solo hay un contacto general, pedí con quién hablar. No mandes los detalles a quien atienda.
- Si no hay manera de llegar, podés acudir a un **coordinador** (*coordinator*): un equipo que no es el fabricante, busca al responsable y ayuda a las dos partes. INCIBE-CERT, en España, y CERT/CC, en Estados Unidos, hacen ese trabajo.

## Un caso resuelto

Caso ficticio. Abel canta en un coro y se instaló en su computadora el programa que el coro usa para compartir partituras. Cargó tres cantantes inventados. Encontró que alguien que se dio de baja puede seguir bajando los archivos con su enlace viejo.

Primero escribió esto:

> Su programa es un colador. Cualquiera entra a todo, en todas las versiones. Tienen 48 horas. Si quieren saber cómo, hablemos de un pago.

Quien lo recibe no puede arreglar nada: no sabe qué pasa, dónde ni cómo verlo. Además, «cualquiera», «todo» y «todas las versiones» no están comprobados. Y pedir plata para contar la falla puede verse como una estafa o, peor, como una extorsión.

Después lo reescribió:

> Encontré una falla en la versión 3.1, instalada en mi computadora con cantantes inventados.
>
> **Qué pasa:** una persona dada de baja sigue bajando partituras con su enlace viejo.
> **Cómo repetirlo:** 1) creá a una cantante; 2) copiá su enlace a una partitura; 3) dala de baja; 4) abrí el enlace sin iniciar sesión. Esperaba un error y se bajó el archivo.
> **Qué no probé:** otras versiones, ni la instalación de ningún coro.
> **Mientras tanto:** si se borra la partitura y se carga otra vez, el enlace viejo deja de andar. Lo probé en mi copia.
> **Contacto:** abel@correo.example. ¿Me confirman que lo recibieron y cuándo podemos hablar de una fecha para contarlo?

## Qué cambió

| Parte | Para qué sirve |
|---|---|
| Versión y dónde se probó | Repetirlo en el mismo programa |
| Qué pasa y qué se esperaba | Entender por qué es una falla |
| Pasos, en una copia propia | Verla con sus ojos, sin tocar datos de nadie |
| Qué no se probó | No prometer de más ni de menos |
| Una medida para mientras tanto, si la probaste | Que alguien se cuide antes del arreglo |
| Contacto y una pregunta | Que la conversación siga |

Pedir una respuesta o proponer una fecha **no es exigir algo a cambio**. Exigir es condicionar: «si no pagan, no digo cómo» o «si no pagan, lo publico».

Fijate en «qué no probé». No le quita fuerza al aviso. Le dice al fabricante dónde tiene que mirar.

> **Fuente:** a quién avisar, qué lleva el primer aviso y por qué no exigir un pago: «Reporting Vulnerabilities», en [Vulnerability Disclosure Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Vulnerability_Disclosure_Cheat_Sheet.html), de OWASP, en inglés, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen en español y ejemplo propio. Que describir la falla y cómo se llegó es lo necesario: [Política de reporte de vulnerabilidades](https://www.incibe.es/incibe-cert/sobre-incibe-cert/politica-reporte-vulnerabilidades) de INCIBE-CERT, solo enlace. Nada de esto es asesoramiento legal.
