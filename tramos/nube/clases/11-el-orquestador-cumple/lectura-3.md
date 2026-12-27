# Un filtro en la entrada (8 min)

Cuando la API ya sabe qué cuenta pide, mira dos cosas antes de dejarlo escrito. Primero, los permisos: si esa cuenta **puede** hacer ese pedido. Después, la **admisión** (*admission*): **qué trae** el pedido. Un filtro de entrada lee el Pod completo y lo acepta o lo rechaza, aunque quien lo mande tenga permiso.

Kubernetes trae uno que aplica perfiles ya escritos. El más exigente se llama **Restricted**. Acá usamos cuatro de sus controles, que son límites de la clase 6 con otro nombre.

## Los cuatro campos

| Campo | Qué límite pide | Qué tiene que decir | Dónde va |
| --- | --- | --- | --- |
| `runAsNonRoot` | Que no corra como root, la cuenta que administra todo | `true` | En el contenedor o en el Pod |
| `allowPrivilegeEscalation` | Que no gane privilegios después, al ejecutar otro programa | `false` | Solo en el contenedor |
| `capabilities.drop` | Sin **capabilities**, las partes en que se dividen los poderes de root | Una lista con `ALL` | Solo en el contenedor |
| `seccompProfile.type` | Con el filtro de **llamadas al sistema**, los pedidos al kernel, el centro del sistema operativo | `RuntimeDefault` o `Localhost` | En el contenedor o en el Pod |

Van adentro de `securityContext`. Hay dos reglas para leerlos:

- **Si está en los dos lugares, vale lo que dice el contenedor.** Si el contenedor no dice nada, vale lo del Pod. Es la regla de nuestro filtro. El de Kubernetes es más estricto: también rechaza un valor malo escrito en el Pod, aunque el contenedor diga el bueno.
- **Se mira cada contenedor.** Uno que falla alcanza para rechazar el Pod entero.

## Un caso resuelto

**Caso ficticio.** Un faro que se visita tiene «mareas», una página con los horarios. Este es su `spec`:

```json
{
  "securityContext": { "runAsNonRoot": true },
  "containers": [
    {
      "name": "web",
      "image": "faro/mareas:2",
      "securityContext": {
        "allowPrivilegeEscalation": false,
        "capabilities": { "drop": ["ALL"] }
      }
    }
  ]
}
```

1. **`runAsNonRoot`:** el contenedor no lo dice. El Pod sí, `true`. Pasa.
2. **`allowPrivilegeEscalation`:** `false`, en el contenedor. Pasa.
3. **`capabilities`:** saca `ALL`. Pasa.
4. **`seccompProfile`:** no lo dice el contenedor y no lo dice el Pod. **Se rechaza.**

Nadie escribió nada peligroso. **Falta un campo**, y el perfil rechaza también la ausencia. En la clase 6, Docker ponía ese filtro solo. Acá tiene que estar escrito.

El error más común al programar un filtro es buscar el valor malo: «rechazá si dice `Unconfined`». Eso deja pasar al que no dice nada. Se escribe al revés: **aceptá solo si dice lo que tiene que decir**.

## Lo que el filtro no mira

- **El resto del perfil.** Restricted pide más. Por ejemplo, no deja montar una carpeta de la máquina (`hostPath`). Con cuatro campos no lo ves.
- **Qué secreto se monta y con qué cuenta corre.** Eso no lo frena ni el perfil completo: montar un secreto es un uso normal. El segundo camino de la lectura anterior pasa por este filtro sin problema.
- **Lo que hace el programa.** Lee la configuración, y no el código.

Entonces, filtro y separación no se reemplazan. El filtro achica lo que un Pod puede hacerle **a la máquina**. Separar espacios decide **a qué secretos y cuentas** llega quien lo crea. Y se necesitan: quien llega a la máquina puede leer claves de otros Pods que corren ahí, también de otro espacio. Por eso, al separar, conviene exigir además el perfil completo. El de cuatro campos no alcanza, porque deja pasar `hostPath`.

## Filtro y bucle, juntos

El filtro de Kubernetes, cuando rechaza, revisa Pods, no ReplicaSets. Si la plantilla está mal, el ReplicaSet se acepta y sus Pods no. El controlador cuenta cero, vuelve a pedir y le vuelven a rechazar. Desde afuera se ve un pedido aceptado y ninguna copia. El arreglo está en la plantilla.

## Uno para decidir

**Caso ficticio.** El faro suma «postales», que abre fotos que manda cualquiera. Quien lo publica dice: «Los cuatro campos están bien, así que lo pongo en el mismo espacio que la clave de cobros». Su Pod corre con una cuenta de servicio propia, sin ningún permiso, y no monta secretos. En ese espacio, la cuenta `folletos` puede crear Pods.

En papel, sin seguir leyendo, anotá quién puede llegar a la clave de cobros y qué cambiarías. El chequeo pregunta por esto.

## Para llevarte

- Kubernetes lleva la cantidad de copias hacia lo escrito. El arreglo que dura es el del archivo.
- Los permisos de RBAC se suman. Ninguno prohíbe.
- Quien crea un Pod llega a los secretos y a las cuentas de servicio de ese espacio. Se separa con otro espacio.
- Un filtro bien escrito pide el valor bueno, y rechaza también lo que falta.

> **Fuentes:** los cuatro controles, sus valores y lo que el perfil pide además, adaptado de «Restricted» en [Pod Security Standards](https://kubernetes.io/docs/concepts/security/pod-security-standards/); que al rechazar revisa Pods y no los recursos que los crean, de [Pod Security Admission](https://kubernetes.io/docs/concepts/security/pod-security-admission/); que quien llega a la máquina puede leer datos de otros contenedores, de [Role Based Access Control Good Practices](https://kubernetes.io/docs/concepts/security/rbac-good-practices/). Son de The Kubernetes Authors, en inglés, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: traducción, recorte a cuatro campos y ejemplos propios. El faro es inventado.
