# Cortar el camino y no el trabajo (8 min)

Encontrado el camino, hay que elegir qué línea cambiar. La buena candidata es la que **da más que lo que pide la tarea**. Ahí se puede achicar sin que nadie deje de trabajar.

## Tres intentos sobre la misma línea

**Caso ficticio.** En un club de buceo, `role/tienda` publica la tienda: crea una máquina nueva y le pone `role/vidriera`. Para eso tiene `ec2:RunInstances` y `iam:PassRole` sobre `*`. Los certificados médicos los lee `role/medico`, que también confía en EC2. Así, `role/tienda` llega a los certificados con el paso **maquina**.

| Intento | ¿Corta hoy? | ¿Y mañana? |
| --- | --- | --- |
| Prohibirle a `role/tienda` leer los certificados | **No.** El pedido lo hace la máquina, con `role/medico`. La prohibición es de otra identidad | No |
| Prohibirle pasar `role/medico` | Sí | **No.** Si se crea `role/medico-2`, también lo puede pasar |
| Permitirle pasar solo `role/vidriera` | Sí | Sí: lo que se cree después no entra |

La tercera nombra **lo que puede**, en vez de lo que no. También dice a qué servicio:

```json
{
  "Sid": "PonerRol",
  "Effect": "Allow",
  "Action": "iam:PassRole",
  "Resource": "arn:aws:iam::111122223333:role/vidriera",
  "Condition": {
    "StringEquals": { "iam:PassedToService": "ec2.amazonaws.com" }
  }
}
```

`role/tienda` conserva una flecha, hacia `role/vidriera`. Está bien: es su trabajo, y termina en la vidriera.

Nombrar no alcanza siempre. Si `role/vidriera` pudiera leer los certificados o tomar otro rol, el camino seguiría. Por eso después de cada cambio se vuelven a correr **dos cosas**: el recorrido, para ver si se cortó, y la tabla de tareas, para ver si todo sigue andando.

## Quien llega a todo

Alguien tiene que crear identidades y dar permisos. Esa identidad llega a todo, y no hay línea que cortar sin dejar la cuenta sin quien la administre. No se la esconde: se la escribe, y se pide algo a cambio.

- **Una cuenta aparte.** Para el correo y el trabajo diario usa otra, con pocos permisos. Así, un descuido de todos los días no entrega la cuenta entera.
- **Segundo factor**, mejor con una llave física o una *passkey*, la credencial que guarda tu dispositivo.
- **Registro y aviso.** Que quede anotado qué cambió, donde esa identidad no lo pueda borrar sola, y que otra persona reciba un aviso.
- **Que nadie más llegue a ella.** Quien puede crearle una clave a quien administra ya administra.

Nada de esto le saca poder. Hace más difícil que lo use otra persona, y más fácil enterarse.

## Lo que un «no llega» no dice

El recorrido mira cinco pasos y las líneas que le diste. No ve, por ejemplo:

- otros servicios que también reciben un rol, ni otras maneras de cambiar permisos;
- a quien entra a una máquina **que ya corre**, o cambia el programa que corre en ella: usa su rol sin crear nada;
- a dos personas que se ponen de acuerdo.

La frase que se puede sostener es «con estos archivos y estos cinco pasos, no llega».

## Un caso para decidir

En el mismo club, `user/ema` renueva la clave de `user/sensor-tanque`, el medidor del tanque de aire. Su línea permite `iam:CreateAccessKey` sobre `user/*`, y `user/lola` lleva la tesorería. Anotá qué cambiarías y qué volverías a correr. El chequeo empieza por ahí.

## Para llevarte

- Un permiso que no nombra datos puede llegar a ellos si deja actuar como otra identidad.
- Una flecha no es una falla. Seguila hasta el final.
- Se corta nombrando lo que la tarea necesita, no prohibiendo lo que hoy asusta.
- Después de cada corte, el recorrido y las tareas.
- Quien administra llega a todo: escribilo y pedí algo a cambio.

> **Fuentes:** la cuenta aparte, el segundo factor, la llave física y el aviso, adaptados de [Super administrator account best practices](https://docs.cloud.google.com/resource-manager/docs/super-admin-best-practices), y quien entra a una máquina con una cuenta puesta, de [Best practices for using service accounts securely](https://docs.cloud.google.com/iam/docs/best-practices-service-accounts), de Google Cloud, en inglés, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: traducción, resumen y ejemplos propios. Limitar qué rol se pasa y a qué servicio, de [Grant a user permissions to pass a role](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_passrole.html) y [IAM condition context keys](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_iam-condition-keys.html); las *passkeys*, de [Security best practices in IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html), de Amazon Web Services, en inglés, solo enlazadas. El club es inventado.
