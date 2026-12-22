# Dónde conviene cortar

## Las preguntas del examen (10 min)

Priorizar es decidir qué se hace primero, con el tiempo que hay. El árbol ayuda con cuatro reglas:

1. **El daño lo pone la raíz.** Todas las ramas terminan en lo mismo. Para elegir entre dos árboles, compará qué se pierde en cada raíz. Para elegir dentro de un árbol, primero van los caminos enteros. Si no alcanza el tiempo para cortarlos todos, empezá por el que puede intentar más gente.
2. **En un AND alcanza con cortar un hijo. En un OR hay que cortarlos todos.** Una medida sobre una rama que ya está cortada no cambia el estado de la raíz.
3. **«No consta» pide una pregunta.** Preguntar puede llevar diez minutos y evitar una compra.
4. **Decidida no es comprobada.** La hoja pasa a cortada cuando la medida se puso y alguien la probó. Después volvé a subir los estados: puede quedar otro camino.

Tampoco descartes un camino solo porque parece raro. Si cortarlo es muy barato, o si la misma medida corta varios, puede convenir sumarlo al plan.

**Caso ficticio.** En una escuela de música, alguien podría leer las preguntas del examen antes del viernes. Este es el árbol, con lo que consta hoy:

| Nodo | Tipo | Estado y constancia |
|---|---|---|
| **Leer las preguntas antes del viernes, sin permiso** | OR | |
| **1** Ver la hoja en la sala de profesores | AND | |
| 1.1 Entrar a la sala | hoja | Posible: queda abierta |
| 1.2 Encontrar la hoja a la vista | hoja | Posible: está sobre la mesa |
| **2** Abrir el archivo de la profesora | AND | |
| 2.1 Conseguir su contraseña | hoja | No consta |
| 2.2 Entrar sin su teléfono | hoja | Cortada: se probó el lunes, y sin el teléfono no deja entrar |
| **3** Recibirla de la imprenta | AND | |
| 3.1 Que la imprenta guarde una copia | hoja | No consta |
| 3.2 Que se la entregue a otra persona | hoja | No consta |

Hay tres propuestas y tiempo para una medida hoy:

- **a.** Guardar la hoja en un cajón con llave.
- **b.** Una contraseña más larga para la profesora.
- **c.** Pedirle a la imprenta que selle los sobres.

Sin ayuda: subí los estados, elegí qué hacer hoy y escribí cómo queda la raíz después. Agregá la pregunta que harías y a quién. Para cada propuesta que no elegiste, anotá en qué te basás. Guardá la hoja: el chequeo vuelve sobre este caso.

## Para llevarte

- La raíz dice qué se consigue. Si es vaga, cualquier rama parece corresponder.
- OR: alcanza con uno. AND: hacen falta todos.
- Una rama vistosa puede estar cortada, y una aburrida, entera.
- Primero mirá los caminos enteros. Después de cada medida comprobada, volvé a subir los estados.

> **Fuentes:** adaptado de [Using attack trees to understand cyber security risk](https://www.ncsc.gov.uk/collection/risk-management/using-attack-trees-to-understand-cyber-security-risk), del NCSC, pasos «Analysing tree nodes» y «Applying mitigation», [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/), y de [Guide to Data-Centric System Threat Modeling](https://csrc.nist.gov/pubs/sp/800/154/ipd), borrador SP 800-154 (2016), de M. Souppaya y K. Scarfone, NIST, sin copyright en EE. UU.: de su parte final sale el aviso sobre los caminos raros y baratos de cortar. Cambios: traducción, síntesis, las cuatro reglas y el caso.
