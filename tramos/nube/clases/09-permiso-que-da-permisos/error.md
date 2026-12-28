# El informe del astillero

Caso ficticio. Un astillero que hace veleros guarda en AWS los planos de sus clientes. Le pidieron a un asistente un informe: quién puede llegar a esos planos. El informe está escrito para esta clase: es ordenado y suena seguro. **Tres de las nueve afirmaciones están equivocadas.**

Estas son todas las identidades de la cuenta, menos la de quien administra, con todas sus líneas. Los depósitos no tienen política propia. «Llegar» quiere decir con los cinco pasos de la clase: tomar, abrir, clave, maquina y escribir.

| Identidad | Quién la puede tomar o usar | Qué permiten sus líneas |
| --- | --- | --- |
| `user/greta` | Greta, de la oficina técnica | Leer `astillero-ejemplo-planos/*` |
| `user/simon` | Simón, de mantenimiento | `iam:CreateAccessKey` sobre `user/sensor-*` |
| `user/otto` | Otto, de sistemas | `iam:UpdateAssumeRolePolicy` sobre `role/render` |
| `user/sensor-grua` | El medidor de la grúa | Guardar en `astillero-ejemplo-mediciones/*` |
| `role/web` | El servicio de contenedores | `ec2:RunInstances`, e `iam:PassRole` sobre `role/estaticos`, solo hacia EC2 |
| `role/estaticos` | EC2 | Leer `astillero-ejemplo-sitio/*` |
| `role/render` | EC2 | Leer `astillero-ejemplo-planos/*` |
| `role/turnos` | El servicio de contenedores | `iam:PassRole` sobre `*` |
| `role/calidad` | `user/greta` | `iam:PutRolePolicy` sobre `role/turnos` |

> **Informe**
>
> 1. `user/greta` lee los planos con un permiso propio, sin actuar como nadie más.
> 2. `role/web` puede crear máquinas y ponerles un rol, y aun así no llega a los planos.
> 3. `role/turnos` llega a los planos: puede ponerle `role/render` a una máquina.
> 4. `user/simon` puede actuar como `user/sensor-grua`, y ese camino no termina en los planos.
> 5. `user/otto` no llega a los planos: su línea no le permite leerlos ni tomar un rol.
> 6. Tomando `role/calidad`, `user/greta` puede cambiar los permisos de `role/turnos`, y eso no la hace actuar como ese rol.
> 7. Si mañana se crea `role/archivo-planos`, que confía en EC2 y lee los planos, `role/web` sigue sin llegar con sus líneas de hoy.
> 8. Si a `role/turnos` le sumaran `ec2:RunInstances`, alcanzaría con prohibirle leer los planos para que no llegue.
> 9. Que `role/web` no llegue con los cinco pasos no dice nada de quien pueda entrar a una máquina que ya corre con `role/render`.

Para cada afirmación que marques, escribí **la línea o la confianza que la refuta**, **por qué**, y **cómo la escribirías bien**. Para las otras, qué las sostiene.

Decidí primero en papel. Después buscá **la prueba mínima** de cada error. La cuenta está en `astillero/nube.json`, en el laboratorio, y tu programa la puede recorrer:

```sh
python3 caminos.py tabla astillero
python3 caminos.py flechas astillero
```

Una de las tres habla de algo que todavía no pasó: esa se prueba con una regla de la clase, no con la tabla.
