# Un objetivo y sus caminos

## La guitarra del depósito (10 min)

Un diagrama muestra por dónde pasan los datos. No dice qué tendría que conseguir alguien para llevárselos. Para eso se dibuja un **árbol de ataque** (*attack tree*): arriba va lo que busca quien ataca y, hacia abajo, las formas de lograrlo.

**Ejemplo resuelto · caso ficticio.** Una sala de ensayo guarda una guitarra en un depósito. El dueño quiere saber cómo se la podrían llevar mientras la sala está abierta.

```mermaid
flowchart TD
  accTitle: Árbol de la guitarra del depósito
  accDescr: La raíz, llevarse la guitarra sin permiso, es un OR con tres ramas. La rama 1, abrir con la llave, es un AND con dos hojas, tomar la llave del cajón y que no haya nadie en el mostrador. La rama 2, entrar por la ventana, es una hoja. La rama 3, pedirla prestada con otro nombre, es un AND con dos hojas, saber el nombre de un socio y que no pidan documento.
  R["Llevarse la guitarra<br/>sin permiso · OR"] --> A["1 Abrir con la llave<br/>AND"]
  R --> B["2 Entrar por<br/>la ventana"]
  R --> C["3 Pedirla con<br/>otro nombre · AND"]
  A --> A1["1.1 Tomar la llave<br/>del cajón"]
  A --> A2["1.2 Que no haya nadie<br/>en el mostrador"]
  C --> C1["3.1 Saber el nombre<br/>de un socio"]
  C --> C2["3.2 Que no pidan<br/>documento"]
```

1. **Escribo la raíz.** Es una sola, y dice qué se consigue y sobre qué. «Atacar la sala» no sirve: no permite decidir si una rama corresponde o no.
2. **Pregunto «¿cómo?».** Cada respuesta es un nodo más abajo. Repito la pregunta en cada nodo nuevo.
3. **Pregunto «¿alcanza con uno?».** Si alcanza con cualquiera de los nodos de abajo, el nodo es **OR**. Si hacen falta todos, es **AND**. Con la llave en la mano y alguien mirando, la rama 1 no funciona: es AND.
4. **Freno.** Un nodo sin nada debajo es una **hoja**. Dejo de abrir cuando puedo comprobar esa hoja con una constancia o con una pregunta concreta.

El número muestra de quién depende cada nodo: 1.2 está debajo de 1. No indica el orden en que pasan las cosas.

### Leer los caminos

Un **camino** es un grupo de hojas que alcanza para llegar a la raíz. En cada OR elegís un hijo; en cada AND los llevás a todos. Acá hay tres: 1.1 con 1.2; 2 sola; 3.1 con 3.2. Son cinco hojas y tres caminos.

### Tres nodos que no van

- **Una medida.** «Poner una reja» es algo que hace el dueño. Se anota al lado, no como rama.
- **Otro objetivo.** «Romper la guitarra» hace daño, pero no se la lleva nadie. Necesita su propio árbol.
- **Un paso que no llega.** «Mirar la guitarra por la ventana» se puede hacer y no acerca a la raíz.

Un árbol tampoco prueba que estén todos los caminos. Conviene que otra persona lo lea y busque el que falta.

Tapá el dibujo y rehacelo de memoria, con sus AND y OR. Después seguí con el chequeo.

> **Fuentes:** adaptado de [Using attack trees to understand cyber security risk](https://www.ncsc.gov.uk/collection/risk-management/using-attack-trees-to-understand-cyber-security-risk), del National Cyber Security Centre del Reino Unido, secciones «What are attack trees?» y «How to build attack trees». Contiene información del sector público con licencia [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Cambios: traducción, síntesis, caso y lista de nodos que no van. Solo enlace: B. Schneier, [Attack Trees](https://www.schneier.com/academic/archives/1999/12/attack_trees.html) (1999), en inglés, sobre los nodos AND y OR y sobre darle el árbol a otra persona para que busque lo que falta.
