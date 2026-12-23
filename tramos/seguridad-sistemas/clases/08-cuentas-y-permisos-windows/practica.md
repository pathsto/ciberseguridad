# Decidir a mano y después con una función

La práctica suma 160 minutos en cinco partes. Podés cortar al terminar cualquiera: «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 3.

**Ayuda permitida: documentación** en las partes 1 a 4: los textos de la clase, el README del laboratorio, los manuales y las páginas enlazadas. Sirve para buscar cómo se usa algo, no para que te den el resultado. En la parte 5, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia.

**No hace falta Windows.** Elegí una vía y anotala:

- **Con Linux o macOS:** necesitás Bash y Python 3.9 o posterior. No se instala nada más. En Windows sirve WSL, el Linux que se instala adentro, o una máquina virtual con Linux.
- **En papel:** hacés las mismas decisiones, escribís la función a mano y la seguís línea por línea con tres casos. Las salidas guardadas están al final.

Todo es un caso ficticio. Los listados son **de ejemplo**: los escribimos para la clase con la forma de `whoami` e `icacls`, recortados, y no salieron de una máquina. Los nombres de grupos van en inglés, como los muestra un Windows en ese idioma.

**Si algo falla, no sigas con el paso siguiente.** Anotá el comando y el mensaje, y mirá «Si algo falla» en el README.

## 1. Dos lecturas y una tabla de cuentas (35 min)

1. Leé en inglés [How AccessCheck Works](https://learn.microsoft.com/en-us/windows/win32/secauthz/how-dacls-control-access-to-an-object) completa: es una página. En la figura, anotá por qué el Thread A no llega a la entrada que lo dejaría pasar.
2. Leé en inglés «Sign in process» en [How User Account Control works](https://learn.microsoft.com/en-us/windows/security/application-security/application-control/user-account-control/how-it-works), hasta «The UAC user experience». Anotá qué programa arranca con el token común y por qué casi todo lo demás también.
3. Mirá los tokens de tres personas del taller. La computadora se llama `FUELLE`:

   ```text
   whoami /all, consola de Ramiro
   FUELLE\ramiro            S-1-5-21-1111111111-2222222222-3333333333-1002
   Everyone                 S-1-1-0        Mandatory group, Enabled by default, Enabled group
   BUILTIN\Users            S-1-5-32-545   Mandatory group, Enabled by default, Enabled group
   FUELLE\Taller            S-1-5-21-1111111111-2222222222-3333333333-1004   Mandatory group, Enabled by default, Enabled group
   FUELLE\Aprendices        S-1-5-21-1111111111-2222222222-3333333333-1005   Mandatory group, Enabled by default, Enabled group

   whoami /all, consola de Celeste
   FUELLE\celeste           S-1-5-21-1111111111-2222222222-3333333333-1003
   Everyone                 S-1-1-0        Mandatory group, Enabled by default, Enabled group
   BUILTIN\Users            S-1-5-32-545   Mandatory group, Enabled by default, Enabled group

   whoami /all, consola común de Nélida
   FUELLE\nelida            S-1-5-21-1111111111-2222222222-3333333333-1001
   Everyone                 S-1-1-0        Mandatory group, Enabled by default, Enabled group
   BUILTIN\Administrators   S-1-5-32-544   Group used for deny only
   BUILTIN\Users            S-1-5-32-545   Mandatory group, Enabled by default, Enabled group
   FUELLE\Taller            S-1-5-21-1111111111-2222222222-3333333333-1004   Mandatory group, Enabled by default, Enabled group

   whoami /all, consola de Nélida abierta como administrador
   FUELLE\nelida            S-1-5-21-1111111111-2222222222-3333333333-1001
   Everyone                 S-1-1-0        Mandatory group, Enabled by default, Enabled group
   BUILTIN\Administrators   S-1-5-32-544   Mandatory group, Enabled by default, Enabled group, Group owner
   BUILTIN\Users            S-1-5-32-545   Mandatory group, Enabled by default, Enabled group
   FUELLE\Taller            S-1-5-21-1111111111-2222222222-3333333333-1004   Mandatory group, Enabled by default, Enabled group
   ```

   De `Mandatory group`, `Enabled by default` y `Group owner` no necesitás nada hoy. Mirá si dice `Enabled group` o `Group used for deny only`.
4. Armá una tabla con cada cuenta y cada grupo: nombre, final del SID, si ese SID es propio de esta máquina o igual en todas, y en qué tokens aparece. En los de Nélida, anotá también si sirve para permitir y negar, o solo para negar.

**Para retomar:** guardá tu tabla y las dos notas de lectura.

## 2. Seis pedidos a mano (30 min)

Estas son las listas de tres archivos. El número de la izquierda es el de la entrada:

```text
C:\Taller> icacls encargos.txt
1  encargos.txt FUELLE\Aprendices:(DENY)(WD,AD)
2               BUILTIN\Users:(R)
3               FUELLE\Taller:(M)

C:\Taller> icacls caja.txt
1  caja.txt FUELLE\celeste:(M)
2           BUILTIN\Administrators:(F)

C:\Taller> icacls planos.txt
1  planos.txt FUELLE\ramiro:(R)
2             FUELLE\Aprendices:(I)(DENY)(RD)
3             FUELLE\Taller:(I)(M)
```

| Pedido | Token | Archivo | El programa pide |
| --- | --- | --- | --- |
| 1 | Ramiro | `encargos.txt` | leer: `RD` |
| 2 | Ramiro | `encargos.txt` | cambiar: `WD`, `AD` |
| 3 | Celeste | `encargos.txt` | leer y cambiar: `RD`, `WD`, `AD` |
| 4 | Nélida, consola común | `encargos.txt` | leer y cambiar: `RD`, `WD`, `AD` |
| 5 | Ramiro | `planos.txt` | leer y cambiar: `RD`, `WD`, `AD` |
| 6 | Nélida, como administrador | `caja.txt` | leer: `RD` |

1. Para cada pedido, recorré la lista desde la 1. Después de cada entrada anotá: ¿ese SID está en el token?, ¿para qué cuenta?, ¿qué falta todavía?
2. Escribí el resultado y **la entrada que lo definió**: la que negó o la que concedió lo último que faltaba. Si se acabó la lista, poné `ninguna`. Al menos un pedido termina así.
3. Marcá el que más dudas te dio y qué dato lo resolvió.

No corras nada todavía: vas a comparar en la parte 4.

**Para retomar:** guardá los seis recorridos completos, no solo el resultado.

## 3. La misma persona, dos tokens (20 min)

Hay un archivo más:

```text
C:\Taller> icacls agenda.txt
1  agenda.txt BUILTIN\Administrators:(DENY)(WD,AD)
2             FUELLE\Taller:(M)
```

1. Completá a mano, con resultado y entrada:

   | Token de Nélida | Leer `caja.txt` | Cambiar `agenda.txt` |
   | --- | --- | --- |
   | Común | | |
   | Como administrador | | |
   | Imaginario: común, pero sin el SID de `Administrators` | | |

2. La página de UAC dice que del token común se quitan los SID de administración; el listado dice `Group used for deny only`. ¿En cuál de los dos archivos da lo mismo una cosa que la otra? ¿En cuál se nota la diferencia?
3. Nélida quiere anotar algo en `agenda.txt` y propone abrir el editor como administrador. ¿Le sirve? ¿Qué entrada cambiarías, si la intención era que pudieran anotar todas las cuentas del grupo `Taller`?
4. En Linux, el equivalente sería `sudo editor agenda.txt`. Escribí una diferencia entre las dos cosas, mirando quién corre el programa.

**Para retomar:** guardá la tabla y tus tres respuestas.

## 4. La regla en Python (45 min)

1. Conseguí el laboratorio. Si tenés `git`, `git clone --depth 1 https://github.com/pathsto/ciberseguridad` lo trae. Si no, en esa misma página, **Code** y **Download ZIP**, y descomprimilo: la primera carpeta se llama `ciberseguridad-main`. En una terminal:

   ```sh
   cd ciberseguridad/tramos/seguridad-sistemas/labs/08-cuentas-y-permisos-windows
   python3 --version
   bash preparar.sh
   ```

   `cd` cambia de carpeta. `python3 --version` tiene que mostrar 3.9 o un número mayor. `bash preparar.sh` crea `trabajo/`, con dos archivos.
2. Abrí `trabajo/respuestas.txt` con un editor de texto y agregá tus seis respuestas, una por línea: número, `permitido` o `negado`, y la entrada o `ninguna`. Todavía no las compruebes.
3. Abrí `caso.py` y buscá `TOKENS` y `LISTAS`. Son los mismos datos, con tres formas de Python:
   - Un token es un diccionario. La clave es el SID y el valor, `"habilitado"` o `"solo-negar"`. `token.get(sid)` devuelve `None` si ese SID no está.
   - Una entrada es un diccionario con `"tipo"`, `"sid"` y `"permisos"`.
   - Los permisos son un **conjunto**, que se escribe entre llaves y no tiene orden ni repetidos: `{"WD", "AD"}`. `a & b` da lo que está en los dos; `a - b`, lo que está en `a` y no en `b`. Un conjunto vacío cuenta como falso: `if not faltan` pregunta si ya no falta nada.

   ¿Dónde quedaron los nombres de las cuentas? ¿Por qué el programa no los necesita?
4. Completá `decidir` en `trabajo/acceso.py`. Devuelve `"permitido"` o `"negado"`, y el número de la entrada, o `None` si no la definió ninguna. `enumerate(lista, start=1)` da el número y la entrada juntos: `for numero, entrada in enumerate(lista, start=1):`. Antes de escribir, poné en un papel los tres finales del recorrido y el caso de un archivo sin lista, que llega como `None`. Un `return` por cada uno.
5. **Predecí** en cuáles de los seis pedidos van a coincidir tu función y tu mano. Después corré:

   ```sh
   bash check.sh
   ```

   Primero revisa tus respuestas a mano. Después muestra una tabla con las tuyas y las de tu función, y prueba la función con 11 casos de una regla cada uno y 3000 al azar. Si algo falla, muestra el caso y lo que contestó tu función, no la respuesta: recorrelo en papel.
6. Comprobá tu tabla de la parte 3 con tu función:

   ```sh
   bash check.sh tabla
   ```

7. Si a los 30 minutos no sale, abrí `resuelto.py`, anotá qué te faltaba, cerralo y volvé a escribir la tuya.
8. Escribí una cosa que esta prueba demuestra sobre tu función y una que no demuestra sobre un Windows de verdad.

En papel: escribí la función, seguila con los pedidos 3, 4 y 5, y compará con las **salidas guardadas**.

**Para retomar:** guardá `trabajo/`, tus predicciones y la salida de `check.sh`.

## 5. El catálogo de películas (30 min)

En papel y **sin ayuda**, por las dos vías. Caso ficticio.

Un estudio digitaliza películas súper 8. En la máquina `CARRETE`, con UAC en su modo clásico, está `catalogo.txt`. Dora dirige el estudio. Fabián está becado: su cuenta se borró en marzo y en junio le crearon otra con el mismo nombre. Los datos están escritos para la clase; los SID van recortados.

| | Dato |
| --- | --- |
| A | `icacls catalogo.txt` muestra: 1) `CARRETE\Becas:(DENY)(WD,AD)`; 2) `S-1-5-21-…-1006:(M)`; 3) `BUILTIN\Administrators:(F)`; 4) `CARRETE\Estudio:(R)`. |
| B | `whoami /all` de Fabián: `CARRETE\fabian`, terminado en 1009; `Everyone`, `BUILTIN\Users`, `CARRETE\Estudio` y `CARRETE\Becas`, todos con `Enabled group`. |
| C | `whoami /all` de Dora, en su consola común: `CARRETE\dora`, terminado en 1001; `Everyone`, `BUILTIN\Users` y `CARRETE\Estudio` con `Enabled group`; `BUILTIN\Administrators` con `Group used for deny only`. |
| D | El editor del estudio pide `RD`, `WD` y `AD` al guardar. A Dora le contesta «Acceso denegado», salvo que lo abra como administrador. |
| E | Una nota de marzo: «Se borró la cuenta de Fabián, terminada en 1006». |

Alguien escribió este informe:

1. «Fabián puede cambiar el catálogo: la entrada 2 es la suya.»
2. «Dora no puede guardar porque la lista niega a los administradores.»
3. «Dora puede leer el catálogo sin elevar, con un programa que pida solo leer.»
4. «Para que Dora guarde sin elevar, agreguemos `Everyone:(M)`: a Becas ya la frena la entrada 1.»

Entregá:

- un dictamen de cada punto, con el dato y la entrada que lo sostienen o lo contradicen;
- los recorridos de tres pedidos: Fabián lee; Dora guarda sin elevar; Dora guarda como administrador;
- el cambio más chico que le permite a Dora guardar sin elevar, y qué harías con la entrada 2;
- dos pruebas después del cambio: una que tenga que funcionar y una que tenga que fallar;
- qué no se puede saber con estos datos.

**Para retomar:** guardá tu dictamen antes de abrir la solución.

## Si tenés un Windows propio

Es opcional y no suma tiempo a la clase. Usá una carpeta nueva tuya, nunca una del trabajo ni una del sistema. Abrí **Símbolo del sistema** (`cmd`), sin elevar:

```bat
cd %USERPROFILE%
mkdir prueba-permisos
cd prueba-permisos
echo hola> nota.txt
icacls nota.txt
icacls nota.txt /deny "%USERNAME%:(WD,AD)"
icacls nota.txt
type nota.txt
echo otra>> nota.txt
icacls nota.txt /remove:d "%USERNAME%"
echo otra>> nota.txt
```

Antes de cada `type` y cada `echo`, escribí si va a funcionar. `type` muestra el archivo y `>>` le agrega un renglón. `/deny` suma una negación y `/remove:d` la saca. No uses `/deny` con la letra `W` sola: `icacls` suma ahí un permiso que también se pide al leer, y no podrías abrir el archivo. Estos comandos salen de la documentación; no los corrimos en un Windows para esta clase. Si uno falla, anotá el mensaje y no lo repitas como administrador.

## Salidas guardadas

Son salidas de este laboratorio, corrido por su `probar.sh` el 23 de diciembre de 2026 en Ubuntu 24.04, con Python 3.12.3. No vienen de un Windows: es la función de referencia aplicada a los datos del caso.

**Miralas después de escribir tus respuestas.** `bash check.sh funcion`, con la función completa:

```text
pedido  a mano            tu función
1       permitido 2       permitido 2
2       negado 1          negado 1
3       negado ninguna    negado ninguna
4       permitido 3       permitido 3
5       permitido 3       permitido 3
6       permitido 2       permitido 2
Tu función: bien en los 11 casos de una regla y en 3000 al azar.
```

`bash check.sh tabla`:

```text
token             leer caja.txt     cambiar agenda.txt
nelida-comun      negado ninguna    negado 1
nelida-elevado    permitido 2       negado 1
nelida-sin-grupo  negado ninguna    permitido 2
```
