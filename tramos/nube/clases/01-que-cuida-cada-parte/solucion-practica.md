# Solución: cuatro servicios, doce situaciones

Tus palabras pueden ser otras. Lo que se compara es la tarea, a quién le toca y qué lo sostiene. Las fuentes se nombran así: **MS** es la página de Microsoft; **NIST**, la SP 800-145; **C1 a C5**, el resumen de lo contratado.

## 1. Las dos fuentes

1. Datos, puntos de conexión (los dispositivos desde los que se entra), cuentas y administración de acceso.
2. Datos del cliente, opciones y configuración, e identidades y usuarios.
3. Que la página es una guía ilustrativa: no da conclusiones legales ni cambia los términos de un acuerdo.
4. En IaaS: «has control over operating systems, storage, and deployed applications». En PaaS y SaaS dice que quien contrata no maneja ni controla los sistemas operativos.
5. Microsoft nombra Azure Disk Storage, un disco para máquinas virtuales, en IaaS, y Azure Storage en PaaS. El NIST nombra el almacenamiento entre lo que se contrata en IaaS. **No es que una esté equivocada:** «almacenamiento» puede ser un disco para tu máquina o un servicio que ya viene armado. La clase usa el segundo.

## 2. La tabla

| Tarea | Máquina virtual (IaaS) | Base administrada (PaaS) | Almacenamiento (PaaS) | Correo (SaaS) | Fila de Microsoft |
| --- | --- | --- | --- | --- | --- |
| Actualiza el sistema operativo | **Nosotros** | Proveedor | Proveedor | Proveedor | Sistema operativo |
| Configura el acceso | Nosotros | Nosotros | Nosotros | Nosotros | Identidades y usuarios; opciones y configuración |
| Cuida los datos | Nosotros | Nosotros | Nosotros | Nosotros | Datos del cliente |
| Responde por el edificio | Proveedor | Proveedor | Proveedor | Proveedor | Centro de datos, anfitriones y red físicos |

**Cambia una sola fila:** la del sistema operativo. En la tabla completa cambian otras, como aplicaciones y controles de red. El acceso y los datos no cambian nunca: por eso «ahora se ocupa el proveedor» deja sin hacer justo esas dos.

Ninguna línea de C1 a C4 contradice la tabla.

## 3 y 4. Las doce decisiones

| N.º | Tarea | ¿De quién? | Fila y fuente | Comprobamos | Pedimos |
| --- | --- | --- | --- | --- | --- |
| 1 | Cerrar el acceso público de esa copia | **Nosotros** | Acceso, almacenamiento. MS: opciones y configuración. C3 | La configuración, y que su dirección ya no abra en una ventana sin sesión | Si quedó anotado quién la bajó, cuando el panel no lo muestra |
| 2 | Reemplazar el disco | **Proveedor** | Edificio, almacenamiento. MS: anfitriones físicos. C3 | Que los archivos se abren. No dice nada del disco | Confirmación del cambio, y qué hicieron con el disco que sacaron |
| 3 | Cerrar la cuenta | **Nosotros** | Acceso, correo. MS: cuentas. C4 | La lista de cuentas, y que esa ya no entre | Nada |
| 4 | Instalar la corrección | **Nosotros** | Sistema operativo, máquina virtual. MS: sistema operativo, IaaS. NIST: IaaS. C1 | La lista de actualizaciones pendientes, dentro de la máquina | Nada |
| 5 | Instalar la corrección | **Proveedor** | Sistema operativo, base. MS: sistema operativo, PaaS. C2 | Nada, o lo que informe el panel | Qué versión corre y desde qué fecha |
| 6 | Falta el contrato | **Pregunta** | C3 no habla de lo borrado, y C5 avisa que hay más | Nada más: ya se miró el panel | La pregunta de abajo |
| 7 | Poner un equipo sano. Instalar el sistema, el programa y su configuración en la máquina nueva | **Los dos** | Edificio: proveedor. Sistema operativo, máquina virtual: nosotros. C1 | Que el catálogo abre y busca bien | Confirmación de que el equipo se reemplazó |
| 8 | Cerrar la puerta y revisar quién pasó | **Proveedor** | Edificio. MS: centro de datos físico | Nada | Qué revisaron, qué encontraron y si tocó a nuestros equipos |
| 9 | Quitarle ese permiso | **Nosotros** | Acceso, base. MS: administración de acceso. C2 | Sus permisos. Y con la identidad del agente: los préstamos se rechazan y el catálogo se sigue leyendo | Nada |
| 10 | Instalar la corrección. Limitar desde dónde se conecta | **Los dos** | Sistema operativo, base: proveedor. Acceso, base: nosotros. C2 | La lista de direcciones, y que desde otra no conecte | Qué versión corre y desde qué fecha |
| 11 | Decidir si se guarda, y borrarla o anotar para qué | **Nosotros** | Datos, almacenamiento. MS: datos | Quién la abre, si se sabe, y que ya no esté si se borra | Nada. O si queda en copias del proveedor después de borrarla |
| 12 | Falta el contrato | **Pregunta** | C4 no habla de los registros, y C5 avisa que hay más | Los últimos 30 días, que no alcanzan | La pregunta de abajo |

Son cinco de nosotros, tres del proveedor, dos de los dos y dos preguntas.

### Las dos preguntas

- **6:** «Del almacenamiento de archivos que contratamos, ¿cuánto tiempo guardan lo que se borra, y cómo pedimos que lo devuelvan?».
- **12:** «Del correo que contratamos, ¿cuánto tiempo guardan los ingresos a una cuenta, y cómo pedimos los de septiembre?».

Vale cualquier pregunta que nombre el servicio, el hecho y un plazo, o si está incluido.

**¿Y si pusiste «nosotros» en la 6, porque los datos son nuestros?** Es cierto que decidir si había otra copia era tarea de la Red. Pero lo que hay que lograr es otra cosa: saber si el proveedor todavía la tiene. Eso no sale de ninguna fila. **¿Y si pusiste «proveedor» en la 12?** Quizás los tenga y quizás no esté obligado a darlos: con la ficha no se sabe.

### Donde es fácil dudar

- **1 y 9 no son del proveedor**, aunque el almacenamiento y la base sean suyos. Él ofrece el permiso; la Red elige a quién se lo da.
- **2 y 5 no son nuestras**, aunque adentro estén nuestros datos. No tenemos cómo cambiar un disco ni cómo entrar en ese sistema.
- **4 y 5 son la misma corrección** y tienen dueños distintos. Lo que cambia es el tipo de servicio.
- **7:** si en lugar de «sistema operativo» pusiste «datos», «acceso» o la fila «aplicaciones» de Microsoft para la parte de la Red, también vale. Lo que no vale es «los dos» sin decir qué hace cada uno.
- **11 no es de acceso.** La planilla ya es privada. La pregunta es si tiene que existir.
- **5 y 10:** si pusiste el panel en «Comprobamos», vale si aclaraste que es lo que informa el proveedor.

Pedir algo de más no está mal, si decís para qué. Lo que se corrige es dar por comprobado algo que solo te contaron.

## 5. La cooperativa de remises

- **a, del proveedor.** La máquina virtual es IaaS, y la tabla diría «cooperativa». Pero el contrato dice otra cosa, y vale el contrato. Las correcciones son del 10 de febrero: tenían que estar el 2 de marzo, y si no, el 6 de abril. La cooperativa puede **comprobarlo** en la máquina, porque ahí entra. Tiene que **pedir** que las instalen y por qué faltan. Si pusiste «los dos» porque reclamar le toca a la cooperativa, también vale.
- **b, de la cooperativa.** El programa es suyo. En la tabla completa es «aplicaciones», que en IaaS es de quien contrata, y el contrato habla solo del sistema operativo. Se **comprueba** con dos cuentas de prueba: ninguna tiene que ver los viajes de la otra. No hay que pedir nada.
- **c, de la cooperativa.** Es acceso. Se **comprueba** con la lista de cuentas de la máquina y viendo que la de Ramón ya no entra. No hay que pedir nada.
- **d.** El contrato respalda **una** parte: las correcciones del sistema operativo. No respalda «la seguridad de su máquina», que también incluye **b** y **c**. Y que esté prometido no muestra que se haya hecho: **a** muestra que no.

Un mensaje posible:

> Al 15 de abril, a nuestra máquina virtual le faltan correcciones del sistema operativo publicadas el 10 de febrero. Según el contrato, tenían que estar instaladas el 2 de marzo. ¿Qué día las van a instalar, y por qué no se hizo en marzo ni en abril? Además: ¿la administración incluye algo más que esas correcciones? Si es así, ¿dónde está escrito?

> **Fuentes:** [Microsoft](https://learn.microsoft.com/es-es/azure/security/fundamentals/shared-responsibility), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es), y NIST, [SP 800-145](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-145.pdf), dominio público en Estados Unidos. Cambios: paráfrasis y aplicación a casos inventados. Por qué preguntar qué se hizo con el disco: de uno roto a veces se pueden recuperar datos, §4.7 de la [SP 800-144](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-144.pdf), página 31.
