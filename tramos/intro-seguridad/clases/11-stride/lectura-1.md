# Seis formas de salir mal

## La bicicletería Rayo (11 min)

El diagrama contesta en qué estamos trabajando. Ahora viene la segunda pregunta: **¿qué puede salir mal?** Contestarla de memoria deja huecos: cada persona anota lo que ya conoce. **STRIDE** es una lista de seis categorías que obliga a preguntar también por lo que no se te ocurrió. El nombre junta sus iniciales en inglés.

Una **amenaza** es algo que podría pasar. No dice que pasó ni que vaya a pasar.

| Categoría | Qué podría pasar | Qué se pierde | Qué preguntar |
|---|---|---|---|
| **Spoofing** | Alguien o algo se hace pasar por otro | Autenticación: saber quién es | ¿Cómo se comprueba quién es? |
| **Tampering** | Se cambia un dato o un programa sin permiso | Integridad | ¿Quién puede cambiarlo y cómo se notaría? |
| **Repudiation** | Alguien niega lo que hizo y no hay con qué mostrarlo | No repudio (*non-repudiation*): poder vincular una acción con quien la hizo | ¿Qué queda anotado y quién puede borrarlo? |
| **Information disclosure** | Alguien conoce un dato que no le corresponde | Confidencialidad | ¿Quién llega a verlo? |
| **Denial of service** | Quien tiene derecho a usar el servicio no puede | Disponibilidad | ¿Qué pasa si deja de responder? |
| **Elevation of privilege** | Alguien hace algo que su permiso no incluye | Autorización: qué puede hacer cada uno | ¿Dónde se comprueba el permiso? |

Los nombres van en inglés porque así los vas a leer en informes y herramientas. Las traducciones varían: la página de Microsoft en español llama «rechazo» a *Repudiation*.

**Ejemplo resuelto · caso ficticio.** La bicicletería Rayo recibe pedidos de reparación por una página. Un programa los guarda en fichas. La mecánica entra con su cuenta y anota el estado y el precio.

| Qué podría pasar | Categoría | Por qué |
|---|---|---|
| Alguien llama, dice que es una clienta y pide su bicicleta | Spoofing | Usa una identidad ajena |
| Alguien sin permiso cambia el precio guardado en una ficha | Tampering | El dato ya no es el que corresponde |
| La mecánica niega haber bajado un precio y la ficha no guarda quién lo hizo | Repudiation | No hay con qué mostrar quién fue |
| Un cliente abre su reparación y ve el teléfono de otro | Information disclosure | El dato no cambió; lo conoció otra persona |
| El sábado la página no responde y nadie puede pedir | Denial of service | El servicio falta cuando hace falta |
| Con la cuenta de la mecánica se pueden cambiar las claves de todos, tarea del dueño | Elevation of privilege | La cuenta es la suya, pero hace más de lo permitido |

1. **Escribo un solo hecho.** «Alguien entra con la clave de la mecánica y baja un precio» tiene dos: hacerse pasar por ella y cambiar el dato. Van en dos filas.
2. **Pregunto qué se pierde con ese hecho.** Clasifico lo que dice la frase, no lo que podría venir después.
3. **Recién entonces pongo el nombre.**

### Pares que se confunden

- **Spoofing o Elevation of privilege.** ¿Se usa una identidad ajena? Es Spoofing. ¿Es la propia, pero con más permiso del que tiene? Es Elevation of privilege.
- **Tampering o Information disclosure.** Mirá el dato. Si cambió, Tampering. Si lo conoció quien no debía, Information disclosure.
- **Repudiation no es mentir.** Quien niega puede tener razón. El problema es que nadie puede mostrarlo.

Tampoco hace falta un atacante. Una página que muestra de más por un error del programa también es Information disclosure.

Tapá la primera tabla y escribí de memoria las seis categorías con lo que se pierde en cada una.

> **Fuentes:** adaptado de [Threat Modeling Process](https://community.owasp.org/Threat_Modeling_Process), sección «STRIDE», de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: traducción, síntesis, preguntas, pares y caso propios. Solo enlace: Microsoft Learn, [Marco de modelado de amenazas](https://learn.microsoft.com/es-es/training/modules/tm-use-a-framework-to-identify-threats-and-find-ways-to-reduce-or-eliminate-risk/1b-threat-modeling-framework), sobre qué propiedad corresponde a cada categoría, y [Divulgación de información](https://learn.microsoft.com/es-es/training/modules/tm-use-a-framework-to-identify-threats-and-find-ways-to-reduce-or-eliminate-risk/5-information-disclosure-seeing-data-i-am-not-supposed-to-see), sobre los casos sin intención.
