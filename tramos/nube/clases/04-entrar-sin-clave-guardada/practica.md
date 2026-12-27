# Ocho identidades y diez tokens (180 min)

La práctica suma 180 minutos en siete partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar. **Si la hacés en dos días, cortá al final de la parte 3.**

**Ayuda permitida: documentación** en las partes 1 a 3, 5 y 6: los textos de la clase, el README del laboratorio y las páginas enlazadas. Sirve para buscar cómo se usa algo, no para que te den el resultado. En las partes 4 y 7, **sin ayuda**: solo tus notas y esta consigna. Es gratis, y no hace falta una cuenta en ninguna plataforma. Internet se usa para la parte 1 y para descargar el laboratorio.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. **Si un paso falla**, anotá el comando y el mensaje, y mirá «Si algo falla» en el README.

**Todos los casos son ficticios.** Los tokens son inventados, no llevan firma y no sirven para entrar a ningún lado. Ningún programa se conecta con nadie. No busques esas organizaciones en internet.

## 1. Cuatro páginas, por partes (25 min)

Están en inglés. Si no leés inglés, podés usar un traductor. Copiá la frase corta en la que te apoyás.

1. **AWS, [Security best practices in IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html).** Las dos primeras secciones: «Require human users to use federation…» y «Require workloads to use temporary credentials…».
   - ¿Con qué pide que entren las personas?
   - ¿Qué recibe un programa que corre en una máquina de AWS? ¿Qué ya no hace falta repartir?
   - ¿Un programa que corre afuera puede usar credenciales temporales?
2. **Google, [Best practices for managing service account keys](https://docs.cloud.google.com/iam/docs/best-practices-for-managing-service-account-keys).** «Rotate service account keys to reduce security risk caused by leaked keys» y la que sigue, «Use expiry times to let keys expire automatically». Una *service account* es la identidad de un programa.
   - ¿Por qué ayuda cambiar una clave que nadie copió, que se sepa?
   - ¿Qué puede pasar en un servicio en producción si la clave vence sola?
3. **Google, [Best practices for using Workload Identity Federation](https://docs.cloud.google.com/iam/docs/best-practices-for-using-workload-identity-federation).** «Use attribute conditions when federating with GitHub…». Un *tenant* es cada organización que usa la misma plataforma.
   - ¿Por qué no alcanza con mirar quién emitió el token?
4. **GitHub, [OpenID Connect reference](https://docs.github.com/en/actions/reference/security/oidc).** «Example subject claims» e «Immutable subject claims». Un *claim* es un dato del token.
   - ¿Cuándo `sub` no dice la rama? Buscá dos casos.
   - ¿Qué problema resuelve el formato nuevo? ¿A qué repositorios les llega solo?

**Si una página no abre**, seguí con las otras y con las lecturas, que explican lo mismo. Anotá cuál faltó.

**Para retomar:** tus respuestas.

## 2. Ocho identidades (35 min)

La **Red de Bibliotecas Populares Calafate**, «la Red», tiene en la nube su catálogo, las copias de seguridad y un agente. Celia Brizuela coordina, Nahuel Ortiz se ocupa de los sistemas y Delia Quiroga carga las fichas del catálogo. Esto anotó Nahuel a mediados de diciembre de 2026:

| Identidad | Para qué entra | Cómo entra hoy |
| --- | --- | --- |
| **Celia** | Mira el panel y los gastos | Usuario y contraseña de la nube, desde 2023 |
| **Nahuel** | Administra todo | Clave de acceso en un archivo de su notebook, desde marzo de 2024 |
| **Delia** | Carga fichas | Con el usuario de Celia, que le pasó la contraseña por correo |
| **Cuenta de emergencia** | Recuperar el acceso si nadie más puede entrar | Contraseña, sin segundo factor, en una planilla compartida con nueve personas |
| **«catalogo-web»** | Lee el catálogo y lo muestra | Corre en una máquina virtual de la nube. Clave de acceso en su archivo de configuración |
| **«copias»** | Guarda y baja las copias de seguridad | Corre en un equipo de la biblioteca central. Es un programa cerrado: solo acepta una clave de acceso, y el fabricante no ofrece otra forma. La clave está en su configuración |
| **«publicador»** | Guarda el catálogo nuevo cuando se acepta un cambio | Corre en GitHub Actions. Clave de acceso guardada en la configuración del repositorio |
| **«asistente-consultas»** | El agente lee lo publicado para contestar | Corre en la misma máquina que «catalogo-web», con una copia de su clave |

Ninguna de esas claves y contraseñas vence. Además, Nahuel averiguó esto:

- La Red ya tiene un lugar de ingreso para el correo, con una cuenta por persona y segundo factor. La nube lo acepta.
- El proveedor da un rol a cada máquina virtual, y puede dar otro a cada contenedor que corra aparte.
- La nube acepta tokens de GitHub Actions.

Hacé una tabla con una fila por identidad y estas columnas:

1. **Cuánto dura** la credencial de hoy.
2. **Quién más la puede usar si se copia.** Decí desde dónde se puede copiar y qué podría hacer quien la tenga. Fijate también si **ya** la usa alguien más.
3. **Qué la reemplaza.** Con qué va a entrar y cuánto va a durar.
4. **Qué dato del caso** te hizo elegir ese reemplazo.

Para una de las filas con clave de acceso no hay reemplazo hoy: decí cuál y qué dato lo muestra. La cuenta de emergencia es otro caso: su contraseña dura a propósito. Escribí qué le cambiarías igual.

**Antes de seguir**, revisá la fila del agente: con tu reemplazo, ¿recibe la misma credencial que el sitio?

**Para retomar:** la tabla.

## 3. La clave que se queda (25 min)

Para la fila que no tiene reemplazo, escribí media página:

1. **Dónde se guarda** y dónde no. ¿Serviría el gestor de secretos de la nube?
2. **Quién la lee**, y qué puede hacer Nahuel sin leerla.
3. **Cada cuánto se cambia.** Elegí un plazo, decí por qué y quién avisa. ¿Le ponés vencimiento?
4. **En qué orden**, para no cortar el trabajo. «copias» corre todas las noches a las 23. Cada paso, con lo que mirás antes de pasar al siguiente. No te olvides de lo que hace pocas veces: bajar una copia para restaurarla.

Ahora cambia un dato:

> **Martes, 10 de la mañana.** La clave está a la vista en una captura de pantalla que se mandó ayer a las 18 a una lista de correo de cuarenta personas. Nahuel puede llegar al equipo en una hora.

5. Escribí el orden de nuevo. Marcá qué paso se movió, cuál desapareció y qué se agregó.
6. ¿Qué **no** arregla desactivar la clave? ¿Y borrar el correo?

Para comparar estas dos partes, la solución está al final de la práctica. Se abre cuando guardás tu resultado: si cortás acá, no la abras todavía, porque también tiene las partes que siguen.

**Para retomar:** la tabla y la media página. **Es el mejor lugar para cortar.**

## 4. Diez tokens en papel (35 min)

Necesitás Python 3.9 o posterior.

1. Descargá [el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo.
2. Copiá la carpeta `tramos/nube/labs/04-entrar-sin-clave-guardada/inicial` a un lugar tuyo y llamala `tokens`.
3. Abrí la terminal, la ventana donde se escriben comandos, y entrá con `cd`, un espacio y la ruta de `tokens`. Si la ruta tiene espacios, va entre comillas.

| Archivo | Qué es |
| --- | --- |
| `tokens.json` | Los datos de diez tokens que pidieron entrar durante 2026 |
| `condicion-comodin.json`, `condicion-nombre.json` y `condicion-identificadores.json` | Las tres condiciones. No se tocan |
| `condicion-mia.json` | La tuya, vacía. Es para la parte 6 |
| `tabla.csv` | Tu tabla: diez renglones para completar |
| `entrar.py` y `condiciones.py` | Los programas. No se tocan |

Los diez pasaron las primeras comprobaciones: firma, emisor, destinatario y vencimiento estaban bien. Esta es la ficha del trabajo que tiene que recibir el rol «publicador»:

> - **F1.** Es el trabajo `publicar` del repositorio `catalogo`. Corre cuando se acepta un cambio en la rama `main`, y no usa ningún ambiente. Es el único que tiene que entrar.
> - **F2.** La organización de la Red en GitHub tiene el identificador `41207733`, y el repositorio `catalogo`, el `880145207`.
> - **F3.** La organización se llamaba `red-calafate`. El 2 de marzo de 2026 pasó a llamarse `bibliotecas-calafate`. Es la misma, con los mismos repositorios. El nombre anterior quedó libre.
> - **F4.** El 1 de octubre, la Red activó el formato nuevo de `sub`, con identificadores.
> - **F5.** En `catalogo` hay otro trabajo, `probar`. Revisa los enlaces en cada pull request, sin ambiente, y también después de cada cambio en `main`, ahí con el ambiente `pruebas`. No publica nada.
> - **F6.** La Red tiene otro repositorio, `talleres`. No publica en el catálogo.

Y estas son las condiciones que alguien propuso para el rol. Las dos primeras se escribieron en enero:

| Condición | Pide |
| --- | --- |
| **comodin** | `StringLike`: `sub` como `repo:red-calafate*` |
| **nombre** | `StringEquals`: `sub` igual a `repo:red-calafate/catalogo:ref:refs/heads/main` |
| **identificadores** | `StringEquals`: `repository_owner_id` igual a `41207733`, `repository_id` igual a `880145207` y `ref` igual a `refs/heads/main` |

4. Abrí `tokens.json` con un editor de texto y completá `tabla.csv`, con un editor o una planilla de cálculo. **No corras nada todavía.**
   - `corresponde`: `si` o `no`. ¿Ese token es del trabajo de la ficha? Se decide con la ficha, no con las condiciones.
   - `dato`: el nombre del dato que lo muestra, como está en el archivo. Si no corresponde, uno que contradiga la ficha. Si corresponde, uno que confirme que el repositorio es el de la Red y que otra cuenta no pueda repetir. Podés poner más de uno: `ref y workflow`.
   - `comodin`, `nombre` e `identificadores`: `si` o `no`. ¿Entraría con esa condición?
   - `explicacion`: queda vacía por ahora.

   Un renglón de otro caso, completo: `T99,no,ref,si,no,no,`. Si un texto lleva comas, va entre comillas dobles.
5. Antes de seguir, escribí cuántos entran con cada condición, y cuántos de esos no corresponden.

**Para retomar:** la carpeta `tokens`, con la tabla completa.

## 5. Lo previsto y lo obtenido (20 min)

1. Corré cada condición. `entrar.py` la compara con los diez tokens:

   ```sh
   python3 entrar.py condicion-comodin.json
   python3 entrar.py condicion-nombre.json
   python3 entrar.py condicion-identificadores.json
   ```

   En Windows, escribí `py` donde dice `python3`. No probamos la práctica en Windows: si algo da distinto, anotalo. Cada renglón dice `entra` o `no entra`, y qué dato lo dejó afuera.
2. Donde previste otra cosa, **no la cambies**: escribí en `explicacion` qué no miraste.
3. Corré el verificador desde tu carpeta `tokens`, con la ruta del repositorio que descomprimiste:

   ```sh
   sh RUTA/tramos/nube/labs/04-entrar-sin-clave-guardada/check.sh . tabla
   ```

   El punto es la carpeta donde estás. Sin `sh`, por ejemplo en Windows: `py RUTA\tramos\nube\labs\04-entrar-sin-clave-guardada\comprobar.py . tabla`. Si falla un renglón, volvé a la ficha antes de cambiarlo. El verificador no lee tus explicaciones: solo mira que estén.
4. Contestá, con los números de los tokens:
   - ¿Cuáles deja entrar **comodin** sin que correspondan? Buscá el pull request y la otra organización.
   - ¿Cuáles que corresponden quedan afuera con **nombre**? ¿Por qué?
   - ¿Qué token entra con **nombre** y no con **identificadores**? ¿Qué pasó con el nombre anterior de la Red?
   - ¿**identificadores** deja entrar alguno que no corresponde? ¿Qué le falta mirar?

**Para retomar:** la tabla, la salida y las cuatro respuestas.

## 6. Tu condición (20 min)

Escribí en `condicion-mia.json` la condición para el rol «publicador», de hoy en adelante. Hoy es mediados de diciembre de 2026: valen el nombre nuevo y el formato nuevo de `sub`. Tiene que:

- dejar entrar al trabajo `publicar` como llega hoy;
- dejar afuera a los siete que no correspondían, y a otros parecidos que trae el verificador.

Los tokens viejos que correspondían pueden entrar o no: ya vencieron. Hay más de una condición correcta. Podés usar `StringEquals`, `StringLike` y `StringNotEquals`, con uno o varios datos: **se tienen que cumplir todos**. Este es el formato, con dos datos de otro caso:

```json
{
  "StringEquals": {
    "repository": "coro-ejemplo/sitio",
    "workflow": "ensayo"
  }
}
```

1. Antes de probarla, escribí qué tokens de los diez van a entrar.
2. Corré `python3 entrar.py condicion-mia.json` y después el verificador completo:

   ```sh
   sh RUTA/tramos/nube/labs/04-entrar-sin-clave-guardada/check.sh .
   ```

   Tiene que terminar en «Todo bien.». Prueba una lista fija de tokens: no prueba todos los posibles. Si no te sale en quince minutos, abrí `solucion/condicion-mia.json` en el laboratorio, copiala y explicá con tus palabras qué deja afuera a cada uno de los siete.
3. ¿Qué pasa con tu condición si la Red vuelve a cambiar de nombre? ¿Falla abriendo, y entra quien no corresponde, o falla cerrando, y queda afuera quien corresponde?
4. Escribí una cosa que tu condición **no** controla, aunque el token sea el que corresponde.

En una cuenta real de AWS, estos datos se escriben con el emisor adelante, `token.actions.githubusercontent.com:sub`, y la condición pide también el destinatario, `aud`. Además, AWS no acepta una condición para GitHub que no mire `sub`: los otros datos se suman a ese. No copies la de la clase en una cuenta de verdad: seguí la guía del proveedor.

**Para retomar:** la condición, la salida y tus respuestas.

## 7. El teatro (20 min)

En papel y **sin ayuda**. Caso ficticio.

Un teatro comunitario tiene en la nube las entradas y un boletín. Su organización en GitHub se llama `teatro-ejemplo`, con el identificador `52210977`. Sus repositorios usan el formato nuevo de `sub`.

> - **G1.** El trabajo `enviar`, del repositorio `boletin`, tiene que recibir el rol «boletin». Usa el ambiente `produccion`. En GitHub, ese ambiente está configurado para aceptar solo la rama `main`.
> - **G2.** El repositorio `boletin` se borró por error en noviembre. Se volvió a crear con el mismo nombre. El de antes tenía el identificador `700312845`; el de ahora, `811460392`.
> - **G3.** «entradas» corre en una máquina virtual de la nube, con una clave de acceso de 2024. Es lo único que corre ahí.
> - **G4.** Mora, la contadora, trabaja afuera del teatro y entra dos veces por año a bajar los gastos. Usa la contraseña de quien dirige.
> - **G5.** El tablero de luces guarda sus programas en la nube. Solo acepta una clave de acceso.
> - **G6.** Hay otro repositorio, `talleres`. Publica la página de los talleres, y también usa un ambiente llamado `produccion`.

Alguien propone esta condición para el rol «boletin»: «Es el formato con identificadores, así que es segura».

```json
{ "StringLike": { "sub": "repo:teatro-ejemplo@*:environment:produccion*" } }
```

Llegan cuatro tokens, con firma, emisor, destinatario y vencimiento bien:

| Token | `sub` |
| --- | --- |
| **a** | `repo:teatro-ejemplo@52210977/boletin@811460392:environment:produccion` |
| **b** | `repo:teatro-ejemplo@52210977/talleres@700349102:environment:produccion` |
| **c** | `repo:teatro-ejemplo@52210977/boletin@811460392:environment:produccion-ensayo` |
| **d** | `repo:teatro-ejemplo@52210977/boletin@811460392:ref:refs/heads/main` |

Entregá, en no más de una página:

- para cada token, si corresponde, si entra con la propuesta y el dato que lo decide;
- qué está mal en la propuesta y tu condición corregida;
- qué habría pasado con el boletín si, antes de noviembre, la condición ya hubiera pedido el identificador `700312845`, y qué harías;
- con qué tienen que entrar «entradas», Mora y el tablero de luces, y cuánto dura cada credencial;
- la clave del tablero se copió, y la función empieza en dos horas: qué hacés ahora y qué riesgo aceptás.

**Para retomar:** guardá tu respuesta antes de abrir la solución.

> **Fuentes:** las páginas de la parte 1 son de Amazon Web Services, solo enlace, y de Google Cloud y GitHub, con licencia [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). El formato de los datos y las condiciones es el de esas páginas, explicado con palabras propias. El laboratorio, los tokens y los casos son propios e inventados.
