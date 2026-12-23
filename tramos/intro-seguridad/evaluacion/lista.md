# Lista para cotejar Introducción a la seguridad

Es la rúbrica del tramo, escrita como casillas que se pueden observar. Se usa después de responder un [caso](casos.md), una práctica con un caso nuevo o el [examinador](examinador.md):

- **Solo o sola:** a partir de lo que escribiste o grabaste.
- **Con otra persona:** ella te da un caso que no viste y marca las casillas mientras respondés, o después con la grabación o el texto.

**Cómo se marca.**

1. Antes de comparar, anotá tu confianza de 1 (muy poca) a 5 (mucha) en cada criterio.
2. Marcá una casilla solo si podés copiar, al lado y en tu hoja, **la frase tuya que la prueba**. Una casilla sin frase no cuenta. Lo que se dijo en general, sin usar el caso, tampoco. En las del diagrama, copiá los nombres y los rótulos tal como están en tu dibujo.
3. Si la frase contradice un dato que el caso te daba al responder, o da por cierto algo que el caso no dice, la casilla no cuenta. Una predicción que no se cumplió sí cuenta: lo que falló se dice en la casilla siguiente. Que sea distinta de «Para comparar» no alcanza para descartarla: vale si se apoya en un dato del caso.
4. Después de marcar, compará con tu confianza: ¿dónde creías saber más de lo que mostraste?

No se suma por estilo, largo ni fluidez.

**Niveles.** Un criterio queda en **logrado** cuando están marcadas todas sus casillas de «Logrado», y en **destacado** cuando además está marcada la de «Destacado», hecho sin que te lo pidieran. Si falta alguna casilla de «Logrado», queda en **todavía no**.

**Los ocho criterios son esenciales.** Para dar el tramo por aprobado para vos, los ocho tienen que quedar en logrado o destacado en un caso nuevo **y** en su variante, otro día. La regla completa, con el examen de verdadero o falso y las pruebas del desafío, está en la [regla de la evaluación](README.md). Los criterios 6, 7 y 8 entrenan lo que pide el oral del tramo, y practicarlos acá no lo reemplaza. Las capas y las dos pruebas del 8 las suma este kit. No hay nota ni promedio: un criterio en «todavía no» no se compensa con otro destacado.

## 1. Qué se protege · esencial

Logrado:

- [ ] Nombré el activo concreto (la información, la cuenta, el servicio), separado del aparato o la pantalla que lo muestra.
- [ ] Dije qué propiedad se afecta (confidencialidad, integridad o disponibilidad) y lo justifiqué con un dato del caso.
- [ ] Separé lo que consta (expuesto, cambiado, interrumpido) de lo que no consta (que alguien lo haya leído o usado).

Destacado:

- [ ] Dije qué otra propiedad se afecta o cuál no aplica en el caso, y por qué.

## 2. Quién pudo y qué consta · esencial

Logrado:

- [ ] Separé el motivo posible de la oportunidad: qué acceso tenía cada persona o cuenta, a qué y para qué.
- [ ] No atribuí el hecho a nadie sin una evidencia que lo una con el cambio, y dije qué constancia faltaría.
- [ ] Dejé abierta al menos otra explicación (un error, otra persona, otra causa).

Destacado:

- [ ] Dije qué tendría que registrar el sistema para que mi conclusión cambiara.

## 3. Riesgo y qué hacer · esencial

Logrado:

- [ ] Estimé la probabilidad y el impacto por separado, con criterios del caso y sin inventar porcentajes.
- [ ] Elegí una respuesta al riesgo (reducir, evitar, aceptar, compartir o transferir) y la justifiqué por el daño que reduce.
- [ ] Escribí el riesgo residual: qué podría fallar aun si la medida funciona.

Destacado:

- [ ] Comparé con otra respuesta posible y dije qué precio tendría.

## 4. Dentro del permiso · esencial

Logrado:

- [ ] Comparé lo que se propone hacer con lo que cubre el encargo (objeto, acción, plazo), aunque el objetivo sea el mismo.
- [ ] Ante lo que el encargo no cubre, propuse frenar y dejar una consulta escrita a quien es responsable, sin ampliarlo. Si lo cubre todo, lo dije y nombré un cambio que quedaría afuera y habría que consultar.
- [ ] Distinguí lo que dice el artículo 153 bis (sin autorización o excediendo la que se tiene) de la regla del camino (autorización escrita), sin declarar que alguien cometió un delito.

Destacado:

- [ ] Escribí el alcance que haría falta: quién encarga, qué se hace, hasta cuándo y qué queda afuera.

## 5. El control que corresponde · esencial

Logrado:

- [ ] Elegí el control que atiende el problema del caso (la credencial y sus factores, el canal con TLS, o el permiso, la consulta o la salida en la aplicación web, lo que puede hacer un agente, o cómo se comprueba quién pide) y dije por qué.
- [ ] Dije por qué al menos otra de las medidas propuestas no atiende este problema.
- [ ] Antes de leer «Para comparar», escribí qué esperaba que mostrara la constancia que pide el caso.
- [ ] Con el dato nuevo, dije si acerté y qué no demuestra ese dato.

Destacado:

- [ ] Delimité hasta dónde llega el control elegido: qué tramo, qué acción o qué uso queda afuera.

## 6. El sistema en un diagrama · esencial

Logrado:

- [ ] Separé en el dibujo las personas y empresas de afuera, los programas y los lugares donde queda algo guardado.
- [ ] Cada flecha dice qué dato lleva y tiene un programa en al menos una punta.
- [ ] Marqué al menos un límite de confianza y dije qué cambia ahí: quién controla o quién tiene permiso.
- [ ] Anoté al lado, como pregunta, algo que el caso no dice y que importa para cuidarlo.

Destacado:

- [ ] Seguí un dato hasta cada lugar donde termina y nombré uno que no se veía a primera vista.

## 7. Tres amenazas · esencial

Logrado:

- [ ] Escribí tres hechos distintos, cada uno en un lugar de mi dibujo.
- [ ] Dije qué se pierde en cada uno y le puse la categoría de STRIDE que corresponde a esa pérdida.
- [ ] De cada uno dije si consta un control, con el dato del caso, o escribí «no consta».

Destacado:

- [ ] Nombré otra amenaza que ya tiene un control o que no corresponde a este sistema, y el dato que lo muestra.

## 8. Cuál primero y con qué capas · esencial

Logrado:

- [ ] Elegí una amenaza y la comparé con otra por el daño, por quién puede intentarla y por lo que consta hoy.
- [ ] Dije qué dato me haría cambiar de idea y qué queda sin resolver.
- [ ] Para la que elegí, separé lo que hoy previene, lo que detecta y con qué se responde, y marqué lo que está vacío o todavía no cuenta.
- [ ] Propuse una medida con sus dos pruebas: un intento que tiene que fallar, o un aviso que tiene que llegar, y algo que tiene que seguir andando.
- [ ] Con el segundo dato, dije qué cambia y qué sigue igual.

Destacado:

- [ ] Nombré dos defensas que caen por la misma causa, y cuál es esa causa.

## Qué repasar si un criterio quedó en «todavía no»

| Criterio | Clases del tramo |
|---|---|
| 1. Qué se protege | 1 · Qué se protege: confidencialidad, integridad, disponibilidad y activos |
| 2. Quién pudo y qué consta | 2 · Pensamiento adversarial: quién ataca y por qué |
| 3. Riesgo y qué hacer | 3 · Riesgo: probabilidad, impacto y qué hacer con cada riesgo; 1, «Permisos y riesgos» y «Recuperación» |
| 4. Dentro del permiso | 4 · Ley y ética desde el día uno: artículo 153 bis y autorización escrita |
| 5. El control que corresponde | 5 · Contraseñas, autenticación y robo de credenciales; 6 · Redes en una clase: qué viaja y para qué sirve TLS; 7 · Ataques web comunes, a nivel intuitivo; 8 · Ingeniería social y phishing; 13 · Agentes como nueva superficie: indirect prompt injection y la lethal trifecta |
| 6. El sistema en un diagrama | 10 · Modelado de amenazas I: diagrama de flujo de datos y límites de confianza |
| 7. Tres amenazas | 11 · Modelado de amenazas II: STRIDE; 8 · Ingeniería social y phishing; 9 · Malware y ransomware: cómo entran y qué hacen; 13 · Agentes como nueva superficie: indirect prompt injection y la lethal trifecta |
| 8. Cuál primero y con qué capas | 12 · Árboles de ataque y cómo priorizar; 14 · Defensa en capas: prevenir, detectar, responder y privilegio mínimo; 9, para separar recuperar un dato de volver a trabajar |

Las clases 15 y 16 no tienen un criterio propio en esta lista: las cubre `vf-rev` en el examen de verdadero o falso, y sobre todo el proyecto con sus dos pares.

## De dónde sale

- Los cinco primeros criterios salen de los contenidos de [el programa del tramo](../tramo.json) (confidencialidad, integridad y disponibilidad; activos, amenazas y vulnerabilidades; pensamiento adversarial; riesgo; ataques comunes; ingeniería social; la ley y la autorización) y de su primera meta: distinguir hechos de hipótesis, evaluar el riesgo y elegir una medida dentro del permiso. Los tres últimos salen de su evaluación sin ayuda: dibujar el diagrama de un sistema nuevo, encontrar tres amenazas y defender cuál atendería primero. El quinto junta las clases 5 a 8 y la 13 porque los casos piden elegir entre sus controles. Para que eso siga valiendo, cada par de casos pide dos controles distintos: A, el permiso en la web; A2, la credencial; B, el canal; B2, la salida en la web; C, el permiso de un agente; C2, cómo se comprueba quién pide. El par A no pide el canal, el par B no pide la credencial y el par C no pide el canal ni la salida: lo que asegura cada clase por separado es el mínimo por criterio del examen de verdadero o falso. Una edición futura de los casos tiene que mantener las dos cosas.
- Los tres niveles y la regla de calificar solo lo demostrado son los de las rúbricas de los desafíos ([la guía de desafíos de Paths To](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md), sección 5).
- Pedir la frase que prueba cada casilla y anotar la confianza antes de comparar responde a un riesgo: una lista propia sin evidencia puede dar falsa seguridad. Es la regla del kit de validación de [la guía de desafíos de Paths To](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md), sección 10.
- La devolución por criterio, que dice qué faltó y qué repasar en lugar de dar solo una nota, sigue a Hattie y Timperley (2007), [The Power of Feedback](https://doi.org/10.3102/003465430298487).
