# Dónde cambia la confianza

## El lavadero, con dos líneas (8 min)

**Caso ficticio.** El lavadero sumó un programa que muestra a la dueña el total del mes. Ella entra con su contraseña; la empleada no puede abrirlo. Los dos programas y las fichas están en una computadora que administra el lavadero.

Un **límite de confianza** (*trust boundary*) marca dónde cambia el nivel de confianza. Se dibuja como una caja de línea cortada, con nombre. Para ubicarlo, hacé dos preguntas sobre cada par de piezas vecinas:

1. ¿Cambia **quién controla** la pieza?
2. ¿Cambia **quién tiene permiso** para usarla?

Si alguna respuesta es sí, entre esas dos piezas pasa un límite.

![El lavadero con dos cajas de línea cortada. L1, Programas del lavadero, encierra P1 Registro, D1 Fichas y P2 Resumen. L2, Solo la dueña, está dentro de L1 y encierra P2. Quedan afuera E1 Empleada, E2 Clienta y E3 Dueña. F6 va de D1 a P2; F7 y F8 van y vuelven entre la dueña y P2.](img/lavadero-limites.svg)

| Flujo nuevo | De → a | Datos |
|---|---|---|
| F6 | D1 → P2 | Importes del mes |
| F7 | E3 → P2 | Contraseña y mes elegido |
| F8 | P2 → E3 | Total del mes |

**L1 sale de la primera pregunta.** El lavadero controla sus programas y sus fichas. No controla lo que escribe una persona ni el celular donde se lee un mensaje.

**L2 sale de la segunda.** El registro lo usa la empleada; el resumen, solo la dueña.

**Los data stores siguen a quienes los usan.** Un data store va adentro de un límite cuando están adentro todos los procesos que, según las constancias, lo leen o lo escriben. Si uno está afuera, el data store queda afuera. D1 queda adentro de L1, pero afuera de L2, porque también lo usa el registro.

Un flujo **cruza** un límite cuando una punta está adentro y la otra afuera. F2 no cruza ninguno. F6 cruza L2, aunque no salga de la computadora. F7 cruza L1 y L2.

**Completá una razón.** Terminá esta frase en tu hoja: «La empleada queda afuera de L1, aunque trabaje en el local, porque…».

### Qué no dice la línea

- **No es una pared.** Dibujar el límite no protege nada. Señala un lugar donde conviene preguntar qué se comprueba y si hay constancia.
- **No depende de la distancia.** Un servidor alquilado en otra ciudad puede quedar adentro, y un equipo del local de al lado, afuera.
- **No desaparece con un canal protegido.** TLS cuida los datos en el camino y permite comprobar con qué servidor hablás. No dice si lo que escribió quien envía es correcto ni si tiene permiso.

> **Fuentes:** adaptado de [Threat Modeling Process](https://community.owasp.org/Threat_Modeling_Process), sección «Data Flow Diagrams», de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: traducción, síntesis, casos y las dos preguntas. Solo enlace: Microsoft, [Secure by Design](https://www.microsoft.com/en-us/securityengineering/sdl/practices/secure-by-design), punto 3.2, en inglés, sobre qué se comprueba en un cruce, y [Límite de confianza](https://learn.microsoft.com/es-es/training/modules/tm-create-a-threat-model-using-foundational-data-flow-diagram-elements/6-trust-boundary-the-trust-zone-change-element), sobre las partes reservadas a administradores; E. Rescorla, [RFC 9846](https://www.rfc-editor.org/rfc/rfc9846.html), §1, en inglés, sobre el alcance de TLS 1.3.
