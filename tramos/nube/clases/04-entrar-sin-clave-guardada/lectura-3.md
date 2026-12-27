# Un token válido no siempre es el que corresponde (8 min)

Un programa puede publicar desde GitHub Actions, el servicio de GitHub que corre trabajos automáticos cuando algo cambia en un repositorio. En lugar de guardar una clave, el trabajo pide un **token**: un texto firmado por la plataforma, que dice de dónde viene y vence pronto. La nube lo comprueba y le da una credencial temporal del rol.

La nube mira cuatro cosas: la **firma**, el **emisor** (quién lo hizo), el **destinatario** (para quién) y el **vencimiento**. ¿Alcanza? No. GitHub usa el mismo emisor para todas las organizaciones. **Cualquier repositorio de GitHub puede conseguir un token con las cuatro cosas bien.** Falta preguntar de quién es, y eso lo decide una **condición** que escribís vos.

## Qué dice el token

| Dato | Qué dice |
| --- | --- |
| `sub` | De dónde viene, en un solo texto |
| `repository` | Organización y repositorio, por nombre |
| `repository_owner_id`, `repository_id` | Lo mismo, por número |
| `ref` | Qué lo disparó: `refs/heads/main` es la rama `main` |
| `workflow` | El nombre del *workflow*: el archivo que dice qué trabajos corren y cuándo |
| `environment` | El ambiente, si el trabajo usa uno |

Un workflow puede tener varios trabajos (*jobs*), y todos traen el mismo `workflow`. En los casos de esta clase cada workflow tiene uno solo, con el mismo nombre: por eso acá `workflow` alcanza para saber qué trabajo es.

`sub` cambia de forma según el caso:

| El trabajo corre por… | `sub` |
| --- | --- |
| Un cambio en la rama `main` | `repo:coro-ejemplo/sitio:ref:refs/heads/main` |
| Un *pull request* | `repo:coro-ejemplo/sitio:pull_request` |
| Un trabajo que usa el ambiente `pruebas` | `repo:coro-ejemplo/sitio:environment:pruebas` |

Un ***pull request*** es un cambio propuesto que todavía no se aceptó. Un **ambiente** (*environment*) es un nombre que agrupa la configuración de un trabajo. Cuando hay ambiente, `sub` no dice la rama.

## Hasta dónde llega un comodín

En `StringLike`, el asterisco `*` reemplaza cualquier cantidad de caracteres: compara letras, no intenciones. `StringEquals` pide que el texto sea igual, y ahí un `*` es solo un asterisco.

**Caso ficticio.** Un coro quiere que publique solo la rama `main` de `sitio`. Alguien escribe:

```json
{ "StringLike": { "sub": "repo:coro-ejemplo*" } }
```

Entra su trabajo. También entra `repo:coro-ejemplo/sitio:pull_request`: un cambio que nadie aceptó ya podría publicar. Y entra `repo:coro-ejemplo-norte/sitio:…`, que es **otra organización**, porque su nombre empieza igual.

Poner la barra, `repo:coro-ejemplo/*`, deja afuera a la otra organización. El pull request sigue entrando. Con `StringEquals` y el texto completo no entra ninguno de los dos.

## Los nombres se pueden volver a usar

En GitHub, si una organización cambia de nombre, el anterior queda libre y otra cuenta lo puede tomar. Si además crea un repositorio con el mismo nombre, sus tokens pueden traer el **mismo** `sub`. La condición compara letras, y son las mismas.

Los **identificadores** numéricos no se reutilizan. Una condición con `repository_owner_id` y `repository_id` distingue a las dos cuentas, y sigue andando si la tuya cambia de nombre.

Por eso GitHub cambió el formato. Los repositorios creados después del 15 de julio de 2026 traen los números en `sub`:

```text
repo:coro-ejemplo@70412/sitio@99381:ref:refs/heads/main
```

Los anteriores siguen con el formato viejo, salvo que alguien active el nuevo o que cambien de nombre o de dueño después de esa fecha. **Mirá un token tuyo antes de escribir la condición:** si esperás un formato y llega el otro, tu propio trabajo queda afuera.

El número dice de qué repositorio viene, y nada más. En ese repositorio corren varios trabajos, en varias ramas. La condición tiene que decir también cuál.

## Un caso para decidir

**Caso ficticio.** Una biblioteca escolar pide `repository_id` igual al de su repositorio, y ninguna otra cosa. Llega el token de un pull request de ese repositorio. Anotá si entra y qué agregarías. El chequeo empieza por ahí.

## Para llevarte

- Preguntá cuánto dura, quién más la puede usar y qué la reemplaza.
- Si una clave tiene que quedar, se escribe por qué y cuándo se cambia. Si se copió, se corta ya.
- Un token válido dice que lo emitió la plataforma. La condición decide si es del trabajo que corresponde.
- Un comodín compara letras. Un nombre se puede volver a usar; un identificador, no.

> **Fuentes:** los datos del token, los formatos de `sub` y el cambio de julio de 2026, adaptado de [OpenID Connect reference](https://docs.github.com/en/actions/reference/security/oidc) y [Renaming an organization](https://docs.github.com/en/organizations/managing-organization-settings/renaming-an-organization), de GitHub; por qué el emisor no alcanza, de [Best practices for using Workload Identity Federation](https://docs.cloud.google.com/iam/docs/best-practices-for-using-workload-identity-federation), de Google Cloud. Están en inglés, con licencia [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: traducción, recorte y ejemplos propios. En inglés y solo enlazada: los identificadores en una condición, de [IAM and AWS STS condition context keys](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_iam-condition-keys.html), de Amazon Web Services. El coro y la biblioteca son propios.
