# Permisos y riesgos: ¿qué acceso exige la tarea? (7 min)

**Taller ficticio.** Hoy cambió un domicilio con autorización. La lista correcta llega después de la salida del reparto y queda una impresión de ayer. Inés empezó esta nota: «Antes de salir cotejaría el domicilio impreso con el cambio autorizado de hoy porque ___». Completala en el chequeo.

## Del pedido al permiso

Para evaluar una tarea, anotá quién la hace, qué información necesita, en qué momento y qué acciones tiene permitidas. Distinguí el encargo de la autorización: el primero describe el resultado deseado; la segunda, lo que se puede hacer aunque nadie lo haya pedido.

**Taller ficticio.** Inés quiere un resumen en pantalla de los mensajes de una carpeta de pedidos. Su asistente de inteligencia artificial está autorizado a leer esa carpeta y a enviar correo. La ficha no menciona otras acciones.

Un correo podría contener instrucciones que el asistente confunda con un pedido de Inés. Esto se llama ***indirect prompt injection***: el pedido llega dentro del material que se procesa. No hace falta probarla. Registrá la conexión como un activo: quién la autorizó, qué puede leer, qué acciones puede ejecutar y cuáles requieren confirmación. No le atribuyas permisos que no figuran.

> **Fuente:** adaptación de [LLM03:2026 Excessive Agency](https://genai.owasp.org/llm2026/llm032026-excessive-agency/), de OWASP GenAI Security Project, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: traducción parcial y simplificación del escenario 1 para el taller; preguntas propias. © 2025 OWASP Foundation, Inc., sin garantía de servicio ni exactitud.

## Del permiso al riesgo

**Caso ficticio.** Inés usa la misma contraseña en el correo y en una cuenta cuyo listado de claves quedó expuesto. Ordenemos el problema antes de elegir una medida.

| Concepto | En el caso |
|---|---|
| Activo: lo que queremos proteger | La cuenta de correo. |
| Amenaza: algo que podría causar daño | Que alguien acceda sin permiso y envíe avisos falsos. |
| Vulnerabilidad: debilidad que lo facilita | Reutilizar la contraseña expuesta. |
| Control: medida para reducir el riesgo | Usar una clave exclusiva y exigir una segunda prueba de identidad (segundo factor). |

En *Su plan de seguridad*, la Electronic Frontier Foundation (EFF) llama **riesgo** a la probabilidad de que se concrete una amenaza y trata las consecuencias por separado. En esta clase seguimos al NIST: para evaluar el riesgo, combiná esa probabilidad con el impacto. No inventes porcentajes. Anotá aparte qué cambiaría si la cuenta permitiera autorizar pedidos en lugar de recibir solo boletines.

> **Fuente:** adaptación de [Su plan de seguridad](https://ssd.eff.org/es/module/avaliando-seus-riscos), de Electronic Frontier Foundation, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: síntesis de la definición de riesgo para compararla con la del NIST.

> **Fuente:** adaptación de [An Introduction to Information Security, SP 800-12 Rev. 1](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-12r1.pdf), Michael Nieles, Kelley Dempsey y Victoria Yan Pillitteri, NIST, [dominio público en EE. UU.](https://www.nist.gov/open/license#techpubs). Cambios: traducción y síntesis de conceptos de riesgo para el taller ficticio. Republished courtesy of the National Institute of Standards and Technology.

> **Fuente:** adaptación de [Crear y mantener contraseñas seguras](https://securityinabox.org/es/passwords/passwords/), de Security-in-a-Box, Front Line Defenders, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: se unieron las recomendaciones sobre claves exclusivas y segundo factor en un ejemplo ficticio.
