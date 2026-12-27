# Solución: dibujar, recorrer y cortar

Tus palabras y tu programa pueden ser otros. Lo que se compara es cada flecha con su línea, adónde termina cada camino y qué sigue andando después del corte. Las salidas son de este laboratorio, con el programa de abajo.

## 1. Las dos páginas

1. **Google.** Nombra tres maneras. *Authenticating as the service account*, actuar como la cuenta o crearle una clave: se parece a **tomar** y a **clave**. *Using resources that have an attached service account*, usar algo que ya tiene una cuenta puesta: se parece a **maquina**, aunque habla sobre todo de máquinas que ya existen. *Allow policy, group, or custom role modifications*, cambiar una política, un grupo o un rol: se parece a **abrir** y a **escribir**. Dejar que alguien use una cuenta con más permisos está bien si se decidió a propósito, para subir por un rato: lo compara con `sudo`. Antes de dar esos permisos pide preguntarse a qué recursos se llega actuando como esa cuenta, si ese acceso se justifica y si hay protecciones sobre cuándo se puede usar.
2. **AWS.** El servicio podría hacer por Alice lo que Alice no puede: «the service could perform Amazon S3 actions on behalf of Alice». Se limita con el recurso de la línea, que dice qué rol, y con la condición `iam:PassedToService`, que dice a qué servicio.

## 2. El dibujo

| Desde | Paso | Hacia | Líneas |
| --- | --- | --- | --- |
| `role/publicar-sitio` | maquina | `role/catalogo-web` | `CrearMaquina` y `PonerRol` |
| `role/publicar-sitio` | maquina | `role/copias` | `CrearMaquina` y `PonerRol` |
| `user/marga` | clave | `user/celia` | `RenovarClaves` |
| `user/marga` | clave | `user/nahuel` | `RenovarClaves` |
| `user/marga` | clave | `user/teo` | `RenovarClaves` |
| `user/marga` | clave | `user/carteleria` | `RenovarClaves` |
| `user/teo` | tomar | `role/mantenimiento` | `TeoLoToma` |
| `role/mantenimiento` | escribir | cualquier permiso | `AjustarPermisos` |

Son ocho, más la de Nahuel a «cualquier permiso».

**Las que parecen y no son:**

- **Celia a los roles.** Tiene `iam:PassRole` sobre `*` y no puede crear máquinas. Es media flecha. Ninguna tarea la pide: conviene sacarla, aunque hoy no lleve a ningún lado.
- **`publicar-sitio` a `asistente-consultas`.** Puede pasar ese rol, y su confianza nombra al servicio de contenedores, no a EC2.
- **`mantenimiento` a los demás roles.** Les puede escribir permisos, y eso no lo hace actuar como ellos. La que cuenta es la que apunta a sí mismo: `role/*` lo incluye.

## 3. El recorrido

El hueco 1:

```python
    crea = permitido(nube, quien, "ec2:RunInstances", MAQUINA)
    pasa = permitido(nube, quien, "iam:PassRole", arn(rol), {"iam:PassedToService": EC2})
    return crea and pasa and confia_en(nube, rol, EC2)
```

El hueco 2:

```python
            if hacia not in caminos:
                caminos[hacia] = caminos[actual] + [(actual, paso, hacia)]
                pendientes.append(hacia)
```

El hueco 3:

```python
    for identidad in caminos:
        if permitido(nube, identidad, accion, recurso):
            return caminos[identidad]
```

```text
Tu programa (huecos 1 a 3)
bien   los 19 casos dan lo que tienen que dar
```

**Los errores más comunes.** En el 2, no preguntar si la identidad ya está: el programa avisa que el recorrido no termina. También, guardar solo el último paso y perder los anteriores. En el 3, poner un `return None` adentro o después del `for`: corta antes de mirar el paso **escribir**, y el camino de Teo desaparece.

**Sin la confianza** aparecen dos flechas de más desde `publicar-sitio`: a `asistente-consultas` y a `mantenimiento`. Ninguno de los dos roles confía en EC2, así que esa máquina no los recibiría.

## 4. Tres caminos

```text
Quién llega a red-calafate-planillas/prestamos/2027-04.csv
  user/celia                directo
  user/nahuel               directo
  user/marga                user/marga --clave--> user/celia
  user/teo                  user/teo --tomar--> role/mantenimiento, role/mantenimiento --escribir--> cualquier permiso
  user/carteleria           no
  role/publicar-sitio       role/publicar-sitio --maquina--> role/copias
  role/catalogo-web         no
  role/copias               directo
  role/asistente-consultas  no
```

- **Marga** puede crear una clave de cualquier usuario. Con una de Celia, lee los préstamos como Celia. Con una de Nahuel, administra la cuenta.
- **Teo** toma `mantenimiento`, que puede cambiar los permisos de cualquier rol, también los propios. Se da el que quiera, y uno puede ser leer los préstamos.
- **El programa que publica el sitio** crea máquinas y elige con qué rol. Si le pone `copias` en vez de `catalogo-web`, lo que corra ahí lee las planillas.

El programa que publica no tiene ningún permiso sobre los préstamos. Lo que Nahuel encontró es cierto: tres identidades los **leen**. Revisar de a uno contesta quién tiene el permiso, no quién puede llegar a alguien que lo tiene. Ninguna de las líneas de estos tres caminos nombra los préstamos.

Marga alcanza a las otras nueve identidades: a los cuatro usuarios con una clave y, a través de Nahuel, a todos los roles. Un camino que pasa por quien administra llega a todo.

## 5. Cortar

**El intento que parece bueno.** Con el `Deny` puesto, la fila no cambia:

```text
  role/publicar-sitio       role/publicar-sitio --maquina--> role/copias
```

El `Deny` frena los pedidos de `publicar-sitio`. Los préstamos los pide la máquina, con `role/copias`.

**Los tres cambios:**

| Línea | Antes | Después |
| --- | --- | --- |
| `PonerRol`, de `publicar-sitio` | `*` | `role/catalogo-web`, y solo hacia `ec2.amazonaws.com` |
| `RenovarClaves`, de Marga | `user/*` | `user/carteleria` |
| `AjustarPermisos`, de `mantenimiento` | `role/*` | `role/catalogo-web` |

La primera queda así:

```json
{
  "Sid": "PonerRol",
  "Effect": "Allow",
  "Action": "iam:PassRole",
  "Resource": "arn:aws:iam::111122223333:role/catalogo-web",
  "Condition": {
    "StringEquals": { "iam:PassedToService": "ec2.amazonaws.com" }
  }
}
```

```text
La nube corregida
bien   las 13 tareas siguen andando
bien   nadie más llega a los préstamos con los cinco pasos, tampoco si mañana se suma otra identidad que los lee
       Cambiaste: user/marga, role/publicar-sitio, role/mantenimiento
```

**Las flechas de después:**

```text
user/nahuel --escribir--> cualquier permiso
user/marga --clave--> user/carteleria
user/teo --tomar--> role/mantenimiento
role/publicar-sitio --maquina--> role/catalogo-web
```

Las tres últimas son tareas escritas, y terminan en la cartelera, el catálogo y los permisos del sitio. La primera se trata en la parte 6.

**Otras maneras que también valen:**

- Darle a Teo la línea `AjustarPermisos`, ya achicada, y borrar `mantenimiento`. Hay una identidad menos que cuidar; a cambio, Teo tiene ese poder todo el tiempo y no solo cuando toma el rol.
- Un prefijo como `role/catalogo-*`. Anda hoy, y va a incluir a todo rol que empiece así: hay que cuidar cómo se nombran.
- Dejar `PonerRol` sin la condición del servicio. Corta estos caminos, y permite usar `catalogo-web` en otros servicios si su confianza algún día los nombra.

**Las que no:** prohibirle a Marga las claves de Celia y Nahuel corta hoy, y vuelve cuando entre otra persona que lee préstamos. Sacarle a `copias` la lectura corta el camino y deja a la Red sin copia.

**Lo que le queda a Teo.** Puede escribir los permisos de `catalogo-web`. Podría darle al sitio la lectura de los préstamos, por error o a propósito. Teo no los leería con estos cinco pasos, pero el sitio sí podría, y es público. El recorrido no lo cuenta porque sigue a una identidad por vez. Algunas maneras de cuidarlo: un aviso cuando cambien esos permisos, que otra persona apruebe el cambio, o un tope de permisos para ese rol, que en AWS se llama *permissions boundary*.

## 6. Quien llega a todo

1. Alguien tiene que crear identidades y cambiar permisos. Quien puede cambiar cualquier permiso puede darse los que le falten. Cortarlo sería sacarle el trabajo.
2. Una elección que se sostiene:

   | Qué | Qué achica | Qué no resuelve | Quién se ocupa |
   | --- | --- | --- | --- |
   | Cuenta aparte para administrar | Que un correo o un programa del día a día entregue la cuenta entera | Lo que haga con la cuenta puesta | Nahuel |
   | Segundo factor con llave física | Que alguien entre solo con la contraseña | Una clave de acceso creada para esa cuenta, si nada le pide el segundo factor | Nahuel, y Celia guarda la llave de repuesto |
   | Registro en un lugar que Nahuel no pueda borrar solo, y aviso a Celia cuando cambia un permiso | Que un cambio pase sin que nadie se entere | No lo impide: avisa después | Celia |

   La cuenta aparte y el segundo factor dificultan el uso; el registro con aviso permite enterarse. También valen que dos personas aprueben un cambio, permisos altos solo por un rato o una cuenta de emergencia guardada, si dijiste qué no resuelven.
3. **Marga**, creando una clave de Nahuel. Y **Teo**, porque quien se da cualquier permiso administra. El segundo factor de Nahuel cuida su ingreso. Una clave nueva es otra manera de entrar, y no lo pide si ninguna política lo exige. Por eso primero se corta el camino, y después se cuida la cuenta.
4. Por ejemplo: «Tres identidades podían llegar a los préstamos sin que nadie lo hubiera decidido: Marga, Teo y el programa que publica el sitio. Achicamos una línea en cada camino y las tareas siguen andando. Siguen llegando vos, Nahuel y la copia nocturna. Miramos cinco maneras de actuar como otra identidad; no miramos quién puede entrar a las máquinas que ya corren. Los permisos dicen quién podía, no si alguien lo hizo: para eso hay que mirar el registro».

## 7. El parque

| Identidad | Llega | Camino |
| --- | --- | --- |
| `user/pablo` | directo | Es su tarea |
| `user/olivia` | **por pasos** | Crea una clave de `user/molinete-1`, y le escribe los permisos que quiera |
| `user/ramon` | **por pasos** | Crea una máquina con `role/juegos`; con ese rol abre la confianza de `role/seguro` y lo toma |
| `role/asistente-parque` | no | Puede pasar cualquier rol, y no puede crear una máquina |
| `role/archivo` | no | Su permiso alcanza a los informes, y el `Deny` gana |

Acá engaña la forma. El único `*` suelto que preocupa es el del asistente, y no llega. Las líneas de Olivia y de Ramón están bien achicadas, cada una con su nombre o su prefijo, y llegan.

**El caso de Olivia.** Las dos líneas nombran solo molinetes, así que achicar más los nombres no cambia nada: alcanza con un molinete. El problema es **juntar** las dos: puede usar una identidad y decidir qué permisos tiene. Se corta separándolas. Por ejemplo, Olivia renueva las claves y otra persona ajusta los permisos. O se le deja adjuntar solo una política ya escrita y aprobada, la de los molinetes, en lugar de escribir cualquiera. En AWS también existe un tope de permisos, el *permissions boundary*, que limita lo que una política puede dar. Si propusiste sacarle una de las dos tareas sin decir quién la hace, falta esa parte.

Si a Ramón lo diste por «no», seguramente frenaste en `role/juegos`: su línea nombra un solo rol, y ese rol no lee informes. Faltaba mirar las flechas que salen de él.
