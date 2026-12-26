# Mirar antes de tocar

## Por qué se empieza así

Te toca cuidar un sistema que armó otra gente. Lo primero que ves suele ser algo mal hecho, y dan ganas de arreglarlo. Hay dos motivos para esperar.

- **No sabés qué depende de eso.** La cuenta rara puede ser la que usa la copia de cada noche.
- **Todavía nadie te dijo qué podés cambiar.** Saber hacerlo no es lo mismo que estar autorizado.

Esta etapa deja cinco papeles cortos: el resultado del uso normal, un inventario, un diagrama, una tabla de quién puede hacer qué y un acuerdo. Las otras etapas del proyecto se apoyan en ellos.

## El uso normal

El **uso normal** es la lista de tareas que la gente hace todos los días y que tienen que salir bien. Sirve para dos cosas:

1. **Conocer.** Si anotás cómo está todo antes y después de una tarea, ves qué toca de verdad.
2. **Comparar.** Más adelante vas a cambiar cosas. Si las tareas pasaban antes y ahora una falla, la rompió algo que cambió en el medio.

Que las tareas pasen no dice que el sistema sea seguro. Dice que esas tareas andan.

## El inventario

El **inventario** (*asset inventory*) lista de qué depende el trabajo: programas, datos, equipos, servicios de otras empresas y personas. La guía del NIST para empresas chicas propone anotar, para cada cosa, para qué se usa, quién responde por ella, qué datos sensibles tiene y qué pasa si se pierde.

En el proyecto sumamos una columna: la **evidencia**, que dice de dónde salió lo que anotaste. Hay tres orígenes, y no valen lo mismo:

| Origen | Ejemplo | Qué puede fallar |
| --- | --- | --- |
| Lo que alguien dice | «Hacemos una copia por día» | Puede ser un deseo o haber dejado de ser cierto |
| Lo que muestra un archivo | En la carpeta hay dos copias | Puede haber otras en otro lado |
| Lo que viste pasar | Corriste la copia y apareció un archivo | Vale para esa vez |

## Un caso resuelto

Caso ficticio. Una ludoteca presta juegos de mesa. Delfina la coordina y Omar arregla la computadora. Un programa manda recordatorios por correo. Omar cuenta: «Todas las noches se guarda una copia de la planilla». En la carpeta `copias` hay tres archivos, y el último tiene fecha de hace cinco semanas.

| id | que_es | quien_responde | datos_sensibles | si_se_pierde | evidencia |
| --- | --- | --- | --- | --- | --- |
| planilla | Préstamos y teléfonos | Delfina | Nombres y teléfonos | No se sabe quién tiene cada juego | `prestamos.ods` |
| copias | Tres archivos; el último, de hace cinco semanas | Omar | Los mismos | No hay de dónde recuperar | `copias/` |
| correo | Servicio de otra empresa que manda los recordatorios | La empresa; Omar tiene la clave | Direcciones y textos | Se avisa por teléfono | Lo dijo Omar; falta verlo |

Mirá tres decisiones:

1. **La segunda fila dice lo que hay, no lo que Omar contó.** Las dos cosas no coinciden. Eso no demuestra que Omar mienta: las copias pueden ir ahora a otro lugar. Va a la lista de lo que no se sabe: «¿Dónde están las copias de las últimas cinco semanas?».
2. **El correo está, aunque no sea de la ludoteca.** Si falla, el trabajo se frena igual. Lo que cambia es quién lo controla.
3. **Nadie arregló nada.** El inventario dice cómo está hoy.

## Lo que no se sabe también se entrega

Una lista de preguntas abiertas parece un trabajo a medio hacer. Es al revés: quien lee un inventario sin ninguna duda no puede distinguir lo que comprobaste de lo que supusiste. Una buena pregunta abierta dice qué falta y cómo se averiguaría.

> **Fuente:** las columnas del inventario y la idea de identificar antes de proteger, adaptadas de «Identify» en [NIST Cybersecurity Framework 2.0: Small Business Quick-Start Guide, SP 1300](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.1300.pdf), del National Institute of Standards and Technology, dominio público en Estados Unidos. Cambios: resumen, traducción propia, columna de evidencia y ejemplo.
