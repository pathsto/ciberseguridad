# Solución: tres modelos para la red de ludotecas

Es una respuesta posible. Otra vale si cada celda se apoya en la ficha. Lo que tiene que coincidir son los dos descartes, la etapa y lo que se rompe primero.

## Parte 1

- El envenenamiento ocurre en el entrenamiento y la evasión, en el uso. Lo dicen las dos fuentes.
- Los datos con los que se entrenó y el propio modelo: sus pesos o cómo está hecho (NIST, §2.1.2). La AESIA los separa en inversión y extracción.
- Porque sirve para probar el sistema contra lo peor y evaluar las defensas (NIST, §2.1.4). Si resiste ahí, dice más que si resiste a quien no sabe nada.

## Parte 2

El del modelo de textos:

```text
notas del mostrador → entrenamiento → archivo en «modelos» → modelo en uso → texto en la pantalla
                                                                   ↑
                                                        comienzo que alguien escribe
```

| Paso | Etapa | Quién lo puede tocar |
| --- | --- | --- |
| Notas y entrenamiento | Entrenamiento | Ciro, que las juntó. La ficha no nombra a nadie más |
| Archivo | Guardado | Las doce personas, o quien robe una cuenta |
| Comienzo de la frase | Uso | Cualquiera que entre a una sede |

El paso más abierto es el comienzo de la frase. En el de mensajes hay dos muy abiertos: la planilla de Puerto y el formulario. En el de dibujos, la ficha de papel en el uso; el archivo, en cambio, lo pueden cambiar doce personas.

## Parte 3

Tres ejemplos que no están en la parte 4:

| Amenaza | Etapa | Qué controla | Qué sabe | Qué rompe | Daño | Quién |
| --- | --- | --- | --- | --- | --- | --- |
| Alguien con la clave marca mal pedidos en la planilla de Sur | Entrenamiento | Datos y etiquetas de una sede | Los ejemplos de esa planilla | Que acierte | Pedidos buenos van a la carpeta que se borra | Ciro, si revisa antes de entrenar |
| Con una cuenta robada, alguien se lleva el archivo de textos y lo prueba en su casa | Guardado | Lee la carpeta | Los pesos | Que guarde lo privado | Busca teléfonos de familias sin que nadie lo vea | Nélida, con los permisos; Ciro, sacando los teléfonos |
| Alguien cambia el archivo de dibujos por uno dañado, que no carga | Guardado | El archivo | Nada especial | Que funcione | Esa mañana los depósitos esperan | Nélida e Irma |

## Parte 4

**Se descartan la 3 y la 6.**

- **3. La copia del modelo de dibujos.** El programa y los pesos ya están publicados: la otra ludoteca los puede bajar, y no hay un secreto que perder. Además, no podría pasar miles de dibujos, porque el escáner lo usa la red. **Volvería** si los pesos dejaran de publicarse y el modelo se pudiera consultar desde afuera. Con uno solo de los dos cambios no vuelve.
- **6. Las fichas raras.** Las fichas no se suman a los datos y el modelo se entrenó una sola vez: no aprende de lo que ve. Un dibujo raro puede hacer fallar **esa** ficha, no las de los demás. **Volvería** si Ciro empezara a sumar las fichas al entrenamiento.

Las seis que se quedan:

| | Etapa | Qué controla | Qué sabe | Qué rompe | Qué daño causa acá | Quién puede corregirlo |
| --- | --- | --- | --- | --- | --- | --- |
| **1** | Uso | El dibujo de su ficha | El programa y los pesos, publicados. No los datos: es caja gris | Que acierte | Se devuelve un depósito que no correspondía, y otra familia puede llevarse el juego incompleto | Nélida, Irma y Ciro |
| **2** | Uso | El comienzo de la frase, las veces que quiera | Ve las respuestas. No conoce los pesos | Que guarde lo privado | Se muestra el teléfono de una familia, **si** el modelo lo memorizó | Ciro, con los datos; Irma, con la pantalla |
| **4** | Entrenamiento | Mensajes y etiquetas de Puerto | Los ejemplos de esa planilla, y nada del modelo | Que acierte | Desde el próximo entrenamiento, pedidos de sala pueden ir a la carpeta que nadie mira | Nélida, con el enlace; Ciro, con la revisión |
| **5** | Uso | El largo del comienzo | Nada | Que funcione | Las tres pantallas esperan mientras se atiende ese pedido | Irma |
| **7** | Guardado | El archivo del modelo | Puede leer el archivo, así que tiene los pesos. No los necesita | Que acierte | Toda la basura llega a la bandeja de Nélida | Nélida, con los permisos; Irma y Ciro, con una comprobación antes de cargar |
| **8** | Uso | El texto de su mensaje | Nada: ni siquiera ve la categoría | Que acierte | Nélida pierde tiempo con un pedido falso | Ciro |

**Lo que suele costar:**

- En la **4**, el daño se ve en el uso, pero se actúa en el entrenamiento.
- En la **7**, el modelo contesta enseguida, así que funciona. Lo que falla es el acierto. Si el archivo nuevo no cargara, sería al revés. Es la etapa de guardado porque no se tocó ningún dato: con solo dos etapas, es un cambio hecho antes del uso.
- En la **1**, tener los pesos ayuda a elegir los trazos. No permite cambiar el modelo del mostrador.
- En la **2**, que pueda pasar no prueba que pase. Hay que medirlo.

## Parte 5

| | En el modelo | Alrededor | Empezaría por |
| --- | --- | --- | --- |
| **1** | Medir con dibujos modificados y entrenar con ellos. Baja las fallas; no asegura que no quede ninguna | Contar las piezas antes de devolver el depósito | Contar las piezas |
| **2** | Sacar nombres y teléfonos de las notas y entrenar de nuevo. Puede quedar alguno escrito de otra forma | Que la pantalla oculte números. Baja la frecuencia; un teléfono en palabras pasa | Los datos. Mientras tanto, apagar la pantalla |
| **4** | Revisar etiquetas por sede y entrenar de nuevo | Cambiar el enlace por un acceso con clave | Los dos: cerrar el enlace no corrige lo que ya se cambió |
| **5** | Casi no ayuda: con uno más rápido, alcanza un comienzo más largo | Un tope de largo y de tiempo por pedido | El tope |
| **7** | No sirve: el modelo bueno no tenía ninguna falla | Que escriba en `modelos` solo quien lo necesita, y comprobar el hash, anotado en otro lugar, antes de cargar | Los permisos |
| **8** | Sumar ejemplos de este tipo y volver a medir. Baja la frecuencia | Que Nélida confirme antes de reservar la sala. El tiempo se pierde igual | Los ejemplos |

- **El arreglo de alrededor evita el daño aunque el modelo falle:** la 1. Si alguien cuenta las piezas, un círculo mal leído no cuesta un depósito, salvo que esa persona cuente mal.
- **Lo de alrededor solo tapa:** la 2. El teléfono sigue en los pesos, y las doce personas pueden leer el archivo.

## Parte 6

- **A. Se queda.** Etapa: entrenamiento. Controla datos y etiquetas; no hace falta que sepa nada del modelo. Rompe que acierte. Daño: desde el domingo, partituras de violín pueden terminar en la carpeta de flauta. Arreglo: revisar lo que se sube antes de entrenar.
- **B. Se descarta.** Las partituras son de dominio público y no se guarda quién las subió: no hay nada privado que perder. **Volvería** si se entrenara con obras inéditas o con anotaciones de los músicos.
- **C. Se queda.** Etapa: uso. Controla el tamaño de la foto; no sabe nada. Rompe que funcione. Daño: la mañana del concierto, las demás fotos esperan. Arreglo: un tope de tamaño, alrededor del modelo.
- **D. Se queda.** Etapa: uso. Controla las consultas; ve el instrumento y la confianza. Rompe que guarde lo privado: acá, el propio modelo. Daño: la orquesta puede perder a las dos que le pagan. Arreglo: un tope de consultas y no mostrar la confianza, que encarecen la copia y no la impiden.

La D se parece a la 3 y la decisión es la contraria: este modelo no está publicado y se puede consultar desde afuera.

**A la archivista:** «Que solo vos toques el archivo cuida una etapa. Cualquiera sube partituras con su etiqueta, el domingo se entrena con ellas y el modelo nuevo contesta distinto. Quien prepara la foto que pregunta también cambia esa respuesta, sin cambiar el modelo».
