# Quién puede tocar cada cosa (8 min)

**La nube** (*cloud*) es usar por internet computadoras, espacio para archivos o programas de otra empresa, y pedirlos o soltarlos cuando hace falta. Esa empresa es el **proveedor**. El servidor existe y está en un edificio, pero no es tuyo.

La pregunta «¿la nube es segura?» no se puede contestar. Esta sí: **«¿a quién le toca esta tarea?»**. La respuesta depende de qué contrataste.

## Tres tipos de servicio

| Tipo | Qué te dan | Por ejemplo |
| --- | --- | --- |
| **IaaS**, infraestructura como servicio | Máquinas virtuales, discos y redes. Adentro de la máquina manda lo que vos instales, desde el sistema operativo | Una máquina virtual |
| **PaaS**, plataforma como servicio | Un lugar ya armado para tu programa o tus datos, sin un sistema operativo que administrar | Una base de datos administrada |
| **SaaS**, software como servicio | Un programa terminado, que se usa | El correo que abrís en el navegador |

Una **máquina virtual** es una computadora hecha por software, con su propio sistema operativo. Una base **administrada** es una base de datos que el proveedor instala y mantiene, y que vos usás. El **panel** es la página web del proveedor donde mirás y configurás lo que contrataste.

## Cuatro tareas

- **Actualizar el sistema operativo:** instalar las correcciones que van saliendo.
- **Configurar el acceso:** decidir quién entra, con qué cuenta, qué puede hacer y qué queda a la vista de cualquiera.
- **Cuidar los datos:** decidir qué se guarda, cómo se protege y hasta cuándo.
- **Responder por el edificio:** el centro de datos, sus máquinas físicas y la red que las une. Tu oficina y tu notebook no entran acá: son tuyas.

Si el servidor estuviera en tu oficina, las cuatro serían tuyas.

## Un caso resuelto

**Caso ficticio.** Una peluquería contrata una agenda de turnos lista para usar. Se abre en el navegador. Es SaaS.

| Tarea | ¿De quién? | Por qué |
| --- | --- | --- |
| Actualizar el sistema operativo | Proveedor | La peluquería no tiene cómo entrar en ese servidor |
| Configurar el acceso | Peluquería | La agenda ofrece cuentas y permisos. Quién tiene una lo decide ella: el proveedor no sabe quién renunció |
| Cuidar los datos | Peluquería | Ella decide si anota ahí el teléfono o la alergia de una clienta, y cuándo lo borra |
| Responder por el edificio | Proveedor | Las máquinas están en su centro de datos |

Para llegar a cada respuesta sirvieron dos preguntas:

1. **¿Quién tiene con qué hacerlo?** Si no podés entrar, no lo podés actualizar.
2. **¿Quién sabe lo que hace falta para decidirlo?** Solo la peluquería sabe quién trabaja ahí.

«Lista para usar» habla del programa. No quiere decir que alguien ya haya decidido por vos quién entra.

Antes del chequeo, tapá la tabla y decí las cuatro tareas con su responsable.

> **Fuentes:** los tres tipos y el reparto, adaptados de [Responsabilidad compartida en la nube](https://learn.microsoft.com/es-es/azure/security/fundamentals/shared-responsibility), de Microsoft, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: paráfrasis, cuatro tareas en lugar de diez áreas y ejemplos propios. Qué es la nube y qué controla quien contrata, del §2 de la [SP 800-145](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-145.pdf) del NIST, en inglés, dominio público en Estados Unidos. Cambios: traducción y paráfrasis. La peluquería y las dos preguntas son propias.
