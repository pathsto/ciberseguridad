# Referencia: el ensayo

## La lista para compararte

Sirve para cualquier sistema. Marcá una casilla solo si podés copiar al lado **la frase que dijiste**, o señalar el lugar del dibujo. «Lo pensé» no cuenta.

**El diagrama**

- [ ] Separé las personas y empresas, los programas y los lugares donde queda algo guardado.
- [ ] Las flechas dicen qué dato llevan.
- [ ] Marqué al menos un límite y dije por qué está ahí.
- [ ] Dejé al lado, como pregunta, algo que no me habían dicho.

**Las tres amenazas**

- [ ] Son tres hechos distintos, cada uno en un lugar del dibujo.
- [ ] La categoría sale de lo que se pierde en cada uno.
- [ ] De cada una dije si consta un control y en qué dato me apoyo.

**La prioridad**

- [ ] La comparé con otra: daño, quién puede intentarlo y qué consta.
- [ ] Dije qué me haría cambiar de idea.
- [ ] Dije qué queda sin resolver.

**El dato nuevo y las repreguntas**

- [ ] Dije qué cambia y también qué sigue igual.
- [ ] Contesté con un dato del caso, o dije que no lo sé y a quién preguntaría.

Las que quedaron vacías dicen qué ensayar. No hay un puntaje que apruebe. Cuando con un sistema nuevo no te quede ninguna vacía, el oral está: lo decidís vos, con tus frases a la vista.

## Qué se podía dibujar

**Caso ficticio.** El dibujo muestra lo que alcanza en diez minutos: diez flechas, con los tres programas y los dos lugares donde se guarda algo. La tabla tiene las quince y está hecha sin reloj.

```mermaid
flowchart LR
  accTitle: Diagrama de flujo de datos resumido del portón de Tres Aljibes
  accDescr: Cuatro entidades externas, E1 Vecino, E3 Quien mira la pantalla, E4 Administradora y E5 Empresa de mantenimiento, quedan afuera del límite L1, Programas del edificio. Adentro están P1 Página, P2 Portón, P3 Administración, D1 Códigos y D2 Historial. Se ven los flujos F1, F3, F6 a F10, F12, F14 y F15. La tabla que sigue agrega E2 Visita y los demás.
  E1["E1 Vecino"]
  E3["E3 Quien mira<br/>la pantalla"]
  E4["E4 Administradora"]
  E5["E5 Empresa de<br/>mantenimiento"]
  subgraph L1["L1 Programas del edificio"]
    P1(["P1 Página"])
    P2(["P2 Portón"])
    P3(["P3 Administración · L2"])
    D1[("D1 Códigos")]
    D2[("D2 Historial")]
  end
  E1 -->|F1| P1
  P1 -->|F3| D1
  D1 -->|F6| P2
  P2 -->|F7| D2
  D2 -->|F8| P2
  P2 -->|F9| E3
  E4 -->|F10| P3
  E5 -->|F12| P3
  P3 -->|F14| D1
  D2 -->|F15| P3
```

| Flujo | De → a | Datos |
|---|---|---|
| F1 | E1 → P1 | Usuario y contraseña; pedido de un código |
| F2 | P1 → E1 | Código para la visita |
| F3 | P1 → D1 | Código, departamento, vencimiento |
| F4, F5 | E1, E2 → P2 | Código marcado en el teclado |
| F6 | D1 → P2 | Códigos con su departamento |
| F7 | P2 → D2 | Departamento, día y hora |
| F8 | D2 → P2 | Últimas veinte aperturas |
| F9 | P2 → E3 | Departamento, día y hora de las últimas veinte |
| F10 | E4 → P3 | Usuario y contraseña; altas y bajas |
| F11 | P3 → E4 | Historial completo |
| F12 | E5 → P3 | La misma cuenta que F10; altas y bajas |
| F13 | P3 → E5 | Historial completo |
| F14 | P3 → D1 | Altas y bajas de códigos |
| F15 | D2 → P3 | Historial completo |

L1 encierra lo del edificio. L2, dentro de L1, encierra P3, que se usa con la cuenta de la administradora. No consta dónde están los programas ni las cuentas. El código que el vecino le pasa a la visita va de persona a persona: se anota al lado.

## Amenazas que valían

| Lugar | Categoría | Hecho | Qué consta |
|---|---|---|---|
| E4 | Spoofing | Alguien de la empresa anterior entra con la cuenta de la administradora | No consta si se cambió la contraseña |
| F9 | Information disclosure | Quien pasa por la vereda ve a qué hora se abre para cada departamento | Consta que se ve desde afuera |
| E4 | Repudiation | Alguien da de alta un código y no se puede mostrar si fue la administradora o la empresa | Usan la misma cuenta |
| D1 | Tampering | Alguien sin permiso agrega un código a la lista | En parte: la cuenta de un vecino no abre P3 |
| P2 | Denial of service | Se corta la luz y nadie puede entrar | Sí: la llave de mano se usó en agosto. Depende de que esté el encargado |
| E1 | Spoofing | Alguien marca números hasta que uno abre | No consta un límite de intentos |
| E1 o P2 | Spoofing o Tampering, según cómo lo cuentes | Alguien abre con un aparato | No consta si este motor lo permite |

Hay otras. Valen si nombran un lugar, un hecho y lo que consta.

**La que no se sostiene:** «una visita usa el código al día siguiente», dicha como abierta. El martes se probó y no abrió. Queda en la lista, con su control.

## Cómo se podía defender

> «Atendería primero la cuenta que comparten la administradora y la empresa, antes que la pantalla. Con esa cuenta se crean códigos y se ve todo el historial, y se puede usar desde lejos. Hoy no consta que la empresa anterior haya perdido el acceso. Cambiaría de idea si me muestran que la contraseña se cambió en marzo. Me queda sin resolver quién usó esa cuenta hasta ahora.»

**Empezar por la pantalla también se defiende:** es lo único que hoy está pasando con seguridad, lo ve cualquiera que pase y se arregla girándola o mostrando menos. Hay que decir por qué va antes que una cuenta que permite crear códigos.

**Empezar por el motor no se defiende con estos datos.** El video asusta, y no consta que este portón se abra así. Lo primero ahí es una pregunta a la empresa, no una compra.

## Qué cambiaba con el dato nuevo

- **Cambia** la amenaza de la cuenta: ya no alcanza con la contraseña vieja. Pasa a tener un control cuando alguien prueba la anterior y no abre.
- **No cambia** lo que se pudo hacer antes. Hay que revisar la lista de códigos: uno creado antes seguiría abriendo.
- **Aparece algo nuevo:** si el portón falla, la empresa no puede entrar a arreglarlo. Hace falta una cuenta propia, que haga solo lo que su tarea necesita, y no volver a pasar la contraseña.
- **En el dibujo,** F12 y F13 se cortan hasta que exista esa cuenta.
- **Lo primero** puede pasar a ser la pantalla o la revisión de códigos. Si ya habías elegido la pantalla, sigue igual: decirlo también es una respuesta.

## Si te faltó tiempo

- **El dibujo te llevó más de quince minutos.** Empezá por el dato que preocupa y dibujá solo lo que toca.
- **Dijiste amenazas sueltas.** Antes de cada una, poné el dedo en un lugar del dibujo.
- **Te quedaste en silencio.** Decí qué estás mirando: «Busco quién más usa esta cuenta».
- **Cambiaste de idea ante cada repregunta.** Volvé a la 1: ¿en qué dato te apoyás?
