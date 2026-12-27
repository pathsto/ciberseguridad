# Solución: ocho identidades y diez tokens

Compará de a una parte. Donde hay más de una respuesta buena, está dicho.

## Parte 1

1. **AWS.** Las personas entran con un lugar de ingreso externo (*identity provider*) que les da credenciales temporales. Un programa en una máquina de AWS recibe credenciales temporales de un rol, y ya no hay que repartir claves largas. Uno de afuera también puede usarlas, pero hay que hacérselas llegar, por ejemplo con un token.
2. **Google.** Una clave puede estar copiada sin que nadie lo sepa. Si se cambia seguido, es más probable que ya no sirva cuando alguien la encuentre. Si vence sola en producción, el servicio se puede cortar.
3. **Google.** GitHub usa la misma dirección de emisor para todas las organizaciones: identifica a GitHub, y no a la tuya.
4. **GitHub.** `sub` no dice la rama si el trabajo usa un ambiente o si lo disparó un pull request. Con una etiqueta de Git tampoco: dice la etiqueta. El formato nuevo evita que otra cuenta, con un nombre reciclado, arme el mismo `sub`. Les llega solo a los repositorios creados después del 15 de julio de 2026, y a los que cambian de nombre o de dueño después de esa fecha.

## Parte 2: la tabla

Ninguna credencial de hoy vence. Todas valen hasta que alguien las retire o las cambie.

| Identidad | Quién más la puede usar si se copia | Qué la reemplaza y cuánto dura | Dato que decide |
| --- | --- | --- | --- |
| **Celia** | **Ya la usa Delia.** También quien lea ese correo. Ve el panel y los gastos, y puede cargar fichas | Su cuenta del ingreso de la Red, con segundo factor. La sesión dura horas. La contraseña de 2023 se retira | Es una persona, y el ingreso ya existe |
| **Nahuel** | Quien copie el archivo o se lleve la notebook. **Puede hacer todo** | Lo mismo: su cuenta del ingreso y una sesión de horas. Se borra la clave | Es una persona. Es la más urgente, por lo que permite |
| **Delia** | Usa la de Celia: el registro no las separa | Su propia cuenta del ingreso, con permiso para cargar fichas y nada más | Es otra persona, con otra tarea |
| **Emergencia** | Nueve personas, y quien consiga la planilla. No tiene segundo factor | Sigue siendo una contraseña que dura. Cambia lo demás: contraseña nueva, segundo factor, guardada fuera de línea y en más de un lugar, aviso cada vez que se usa, y cambio después de usarla | Tiene que andar cuando el ingreso normal falla |
| **«catalogo-web»** | Quien lea la configuración o una copia de la máquina. **Ya la usa el agente** | El rol de su máquina. Temporal, y se renueva sola | Corre en la nube |
| **«copias»** | Quien lea la configuración del equipo. Puede bajar las copias de seguridad, con los datos de toda la Red | **Nada, hoy.** Sigue con una clave de acceso | Solo acepta eso, y el fabricante no ofrece otra forma |
| **«publicador»** | Quien consiga la clave guardada en el repositorio. Puede cambiar el catálogo | El token de GitHub Actions, cambiado por una credencial temporal. Una hora alcanza y puede ser menos | La nube acepta esos tokens |
| **«asistente-consultas»** | Quien lea su configuración. Entra como si fuera el sitio | Un rol propio, en un contenedor aparte. Temporal, y se renueva sola | Es otra identidad, con otra tarea |

**La fila del agente.** Si contestaste «el rol de la máquina», la clave desaparece, pero el agente y el sitio reciben **la misma** credencial. No se le puede dar menos al agente, y el registro no dice cuál fue. Por eso va aparte. Otra máquina virtual también sirve. Lo mismo al revés: puede moverse el sitio.

**La duración.** El caso no da los números. Está bien cualquier plazo de minutos u horas que digas cómo se elige. En AWS, la sesión con un token dura una hora si no se pide otra cosa.

**Si pusiste un segundo factor en la contraseña de Celia y nada más**, mejora, y la credencial sigue sin vencer.

## Parte 3: la clave de «copias»

1. **Dónde.** En la configuración del programa, en ese equipo, en un archivo que lea solo la cuenta con la que corre. No en la planilla, un correo o un repositorio. El gestor de secretos de la nube no lo resuelve: para pedirle la clave, el equipo tendría que mostrar otra credencial, y habría que guardarla ahí mismo. Además, el programa solo acepta su clave.
2. **Quién la lee.** El programa. Nahuel administra el equipo y podría verla, pero no le hace falta: crea una nueva, la pone y retira la anterior. Los permisos de la clave son los de la tarea de «copias».
3. **Cada cuánto.** Por ejemplo, cada 90 días, que es lo que recomienda Google como mínimo, y siempre que se vaya alguien que administra. AWS no da un plazo. Otro plazo también vale si tiene motivo, fecha y responsable. **Sin vencimiento automático:** si nadie la cambia a tiempo, una noche no hay copia. Google sí lo sugiere para una herramienta de otra empresa que solo acepta claves, cuando el acceso es temporal. «copias» corre todas las noches. Mejor un aviso dos semanas antes, y otro si una copia no aparece. Si elegiste ponerle vencimiento, tiene que haber algo que avise antes, y decir qué pasa si nadie lo atiende.
4. **El orden, sin apuro:**

| Paso | Qué mirar antes de seguir |
| --- | --- |
| Crear la clave nueva | La vieja sigue activa |
| Ponerla en el programa, de día | El programa la leyó |
| Correr una copia a mano y **bajar una vieja** a un lugar de prueba | Las dos cosas andan con la nueva |
| Dejar pasar la copia de las 23 | La copia de la noche está |
| Ver cuándo se usó la vieja por última vez | Después del cambio no la usó nadie. Si alguien la usó, averiguar quién antes de seguir |
| Desactivar la vieja | La copia de la noche siguiente está |
| Borrarla, una semana después | Nadie la pidió |

   Tu orden puede juntar pasos. Lo que no cambia: primero crear, después comprobar, recién entonces retirar, y desactivar antes de borrar.

5. **Si ya se copió, el martes a las 10:**
   - **Desactivar la vieja ahora**, desde la nube. No hace falta llegar al equipo. La próxima copia es a las 23: hay trece horas para poner la nueva, y casi seguro no se pierde ninguna.
   - Crear la nueva, ir al equipo, ponerla y correr una copia a mano.
   - Mirar el registro **desde las 18 de ayer**: qué se hizo con la clave vieja y qué no fue el programa. Anoche corrió una copia, y esa se espera.
   - Comprobar que las copias guardadas están y que una se puede restaurar: la clave también permite guardar.
   - Cortar las credenciales temporales que alguien haya pedido con ella, cambiando los permisos, o anotar hasta cuándo pueden valer.
   - Borrar la vieja cuando ya no haga falta para investigar.

   **Se movió** desactivar: pasó al principio. **Desapareció** la espera con las dos activas. **Se agregó** mirar el registro, revisar las copias y cortar lo temporal. Crear la nueva primero y desactivar la vieja enseguida también vale, si es cosa de minutos. Esperar a llegar al equipo suma una hora con la clave abierta, sin ganar nada: a esa hora no hay ninguna copia corriendo.
6. **Desactivar la clave no arregla** lo que ya se bajó, lo que se cambió ni las credenciales temporales que siguen valiendo. **Borrar el correo no arregla** nada de la clave: cuarenta personas ya lo pudieron leer o guardar.

## Parte 4: los diez tokens

«Sí» en las tres últimas columnas quiere decir que entra.

| Token | ¿Corresponde? | Dato que lo muestra | comodin | nombre | identificadores |
| --- | --- | --- | --- | --- | --- |
| **T01** | **Sí** | Los dos identificadores son los de F2 | sí | sí | sí |
| **T02** | No | `ref`: es un pull request | **sí** | no | no |
| **T03** | No | `repository_owner_id`: es otra organización, `red-calafate-sur` | **sí** | no | no |
| **T04** | No | `repository_id`: es `talleres` | **sí** | no | no |
| **T05** | No | `ref`: es la rama `main-pruebas` | **sí** | no | no |
| **T06** | No | `environment` y `workflow`: es el trabajo `probar` | **sí** | no | **sí** |
| **T07** | **Sí** | Los dos identificadores. Cambió el nombre (F3) | no | no | sí |
| **T08** | No | Los dos identificadores: otra cuenta tomó el nombre anterior | **sí** | **sí** | no |
| **T09** | **Sí** | Los dos identificadores, que ahora también están en `sub` (F4) | no | no | sí |
| **T10** | No | `ref`: es un pull request | no | no | no |

Otros datos que también valen: `sub` en T02 a T06 y en T10; `workflow` en T02 y T10; `repository` en T03 y T04. En **T08**, `sub` y `repository` **no** sirven: son iguales, letra por letra, a los de T01.

## Parte 5

Entran 7 con **comodin**, 2 con **nombre** y 4 con **identificadores**. Esta es la salida real de la tercera, corrida con Python 3.14.4 en Linux:

```text
$ python3 entrar.py condicion-identificadores.json
T01  entra
T02  no entra  por ref (refs/pull/18/merge)
T03  no entra  por repository_owner_id (55018462), repository_id (902776314)
T04  no entra  por repository_id (880149961)
T05  no entra  por ref (refs/heads/main-pruebas)
T06  entra
T07  entra
T08  no entra  por repository_owner_id (60733915), repository_id (931520488)
T09  entra
T10  no entra  por ref (refs/pull/31/merge)
Entran 4 de 10.
```

- **comodin** deja entrar a seis que no corresponden: T02, T03, T04, T05, T06 y T08. T02 es el pull request, un cambio que nadie aceptó. T03 es la otra organización: `red-calafate-sur` empieza igual.
- **nombre** deja afuera a T07 y T09, que son de la Red con el nombre nuevo. La condición quedó escrita con el anterior.
- **T08** entra con **nombre** y no con **identificadores**. El nombre quedó libre en marzo y otra cuenta lo tomó. La condición sigue confiando en unas letras que ya son de otro.
- **identificadores** deja entrar a T06, el trabajo `probar`. Mira de qué repositorio y de qué rama viene, y las dos cosas están bien. No mira **qué trabajo** es.

## Parte 6: tu condición

Una que sirve, con un solo dato:

```json
{
  "StringEquals": {
    "sub": "repo:bibliotecas-calafate@41207733/catalogo@880145207:ref:refs/heads/main"
  }
}
```

Otra, con cuatro:

```json
{
  "StringEquals": {
    "repository_owner_id": "41207733",
    "repository_id": "880145207",
    "ref": "refs/heads/main",
    "workflow": "publicar"
  }
}
```

De los diez, la primera deja entrar solo a T09. La segunda, a T01, T07 y T09. La primera saca a `probar` porque, con un ambiente, `sub` termina en `environment:pruebas`. Hay otras correctas. Esta es la salida real del verificador, con la primera y la tabla de arriba:

```text
$ sh check.sh .
La tabla de los diez tokens
bien   los diez tokens están decididos, con un dato que lo muestra
bien   previste lo mismo que dan las tres condiciones
Tu condición
bien   entra el trabajo que publica hoy
bien   quedan afuera los 16 que no corresponden
Todo bien.
```

- **Si la Red vuelve a cambiar de nombre**, la primera deja de aceptar su propio trabajo: falla cerrando. Molesta, y no le abre a nadie. La segunda sigue andando, porque no mira nombres.
- **Lo que no controlan.** Por ejemplo: qué hace el trabajo una vez adentro, que depende de los permisos del rol; quién puede aceptar cambios en `main`; o si lo que publica está bien. La primera tampoco distingue a otro trabajo que corra en `main` sin ambiente.

## Parte 7: el teatro

| Token | ¿Corresponde? | ¿Entra con la propuesta? | Dato que decide |
| --- | --- | --- | --- |
| **a** | Sí | Sí | Repositorio `811460392` y ambiente `produccion` (G1 y G2) |
| **b** | No | **Sí** | El repositorio es `talleres` (G6). El `*` después de la `@` se lo saltea |
| **c** | No | **Sí** | El ambiente es `produccion-ensayo`. El `*` del final lo deja pasar |
| **d** | No | No | No usa ningún ambiente, y `enviar` sí. No termina en `environment:…` |

**La propuesta** tiene la forma del formato nuevo y no mira ningún identificador: están tapados por un comodín. Corregida:

```json
{ "StringEquals": { "sub": "repo:teatro-ejemplo@52210977/boletin@811460392:environment:produccion" } }
```

La rama no figura, y acá se cubre de otro modo: el ambiente solo acepta `main` (G1). Si alguien cambia esa configuración, la condición no se entera.

**Con el identificador `700312845`**, el boletín habría dejado de salir al volver a crear el repositorio: es otro, aunque se llame igual. Falló cerrando, que es lo que se busca. Se comprueba que el nuevo es del teatro y se cambia el número. No se arregla con un comodín.

**Las identidades.** «entradas»: el rol de su máquina, temporal y renovado solo. Mora: su propia cuenta, con segundo factor, permiso para bajar los gastos y una sesión de horas. Que entre dos veces por año no justifica compartir la contraseña, que además hay que cambiar. El tablero: clave de acceso, con permiso solo para sus programas, plazo de cambio y responsable.

**La clave del tablero**, a dos horas de la función. Hay dos salidas buenas, según lo que se sepa:

- Si poner una nueva lleva minutos: crear, poner, probar y desactivar la vieja, todo antes de la función.
- Si el tablero ya tiene cargados los programas de hoy: desactivar ahora y poner la nueva después.

Dejarla activa hasta mañana es aceptar que otra persona pueda leer o pisar los programas del tablero. Puede ser una decisión, si se escribe y alguien la toma. No es «no pasa nada». En los tres casos, después se mira el registro.
