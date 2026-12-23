# Entregarla solo a quien la usa

## Un archivo y alguien que lo entrega

La clave va a vivir en un archivo que lee **solo root**: `/etc/turnos/clave-humedad`, en una carpeta que también es solo de root. Con eso se cierran las demás cuentas, y también se queda afuera `turnos`, que no es root.

Falta quien haga el pase. systemd corre como root y es el que arranca el servicio, así que puede leer el archivo y dejarle una copia. Se le pide con una línea:

```ini
LoadCredential=clave-humedad:/etc/turnos/clave-humedad
```

A la izquierda de los dos puntos va un **nombre**, que elegís vos. A la derecha, la **ruta** del archivo. systemd le llama **credencial** a lo que entrega así. Al arrancar el servicio:

1. lee el archivo, como root;
2. copia el contenido en una carpeta de ese servicio, `/run/credentials/turnos.service/`, que se guarda en memoria y no en el disco;
3. deja entrar ahí solo a la cuenta del servicio y a root;
4. le pasa al programa la **ruta** de la carpeta, en la variable `CREDENTIALS_DIRECTORY`;
5. cuando el servicio para, borra la copia.

En el entorno viaja una ruta, no la clave. Quien la vea sabe dónde está y no puede entrar.

## El programa tiene que buscarla ahí

`LoadCredential=` no cambia el programa. `turnos.py` ya sabe hacerlo: si no le dan la clave de otra forma, abre `clave-humedad` en esa carpeta. En Python son tres líneas:

```python
carpeta = os.environ["CREDENTIALS_DIRECTORY"]
with open(os.path.join(carpeta, "clave-humedad"), encoding="utf-8") as f:
    clave = f.read().strip()
```

`strip()` saca el fin de línea que deja el editor. Sin eso, la clave tendría un carácter de más y la rechazarían.

Muchos programas no conocen systemd y aceptan la ruta de un archivo. Para esos, en la unidad se escribe `%d`, que systemd reemplaza por la carpeta: `Environment=ARCHIVO_CLAVE=%d/clave-humedad`.

## Las que se parecen

| Línea | Dónde queda la clave | ¿Sirve para un secreto? |
| --- | --- | --- |
| `LoadCredential=` | En un archivo aparte, que lee root | Sí |
| `LoadCredentialEncrypted=` | En un archivo aparte, cifrado | Sí. En el disco queda cifrada |
| `SetCredential=` | Escrita en la unidad | **No**: es para datos que no son secretos |
| `EnvironmentFile=` | En un archivo aparte, y después en el entorno | A medias: no la muestra `systemctl show`, y la heredan los programas que el servicio arranque |

`SetCredential=` es la más engañosa: se llama credencial, el programa la recibe igual, y la lee cualquiera. Cerrar el archivo de la unidad tampoco la salva, porque systemd le contesta ese dato a quien lo pida.

## Lo que esto no cubre

- **root la sigue viendo**, y también quien pueda usar `sudo` sin límites. Es así con cualquier entrega en el mismo equipo.
- **El propio servicio la tiene.** Si una falla de `turnos` deja que otra persona lo maneje, esa persona tiene la clave. Por eso conviene que cada servicio tenga la suya y que permita poco.
- **Lo que el programa haga con ella.** Si la anota en el registro, sale por ahí. En `turnos` lo hace la opción `--detalle`.
- **El disco cifrado no reemplaza esto.** Cifrar el disco entero protege ese archivo con el equipo apagado; una vez que arrancó, quien decide quién lo lee es el sistema.

## Completá vos

Caso ficticio. En un vivario, el servicio `terrario` pide la temperatura con una clave. Alguien preparó esto:

```ini
[Service]
User=terrario
SetCredential=clave-sensor:viv_3f…
ExecStart=/usr/bin/python3 /opt/terrario.py --registrar-todo
```

La clave se puede ver por ______. La línea que hay que cambiar es ______, y queda así: ______. El archivo nuevo tiene que ser de ______ y con permisos ______. Antes de darlo por bueno habría que mirar qué hace ______, porque ______.

> **Fuente:** qué hace cada directiva, dónde queda la copia y quién la lee, de `LoadCredential=`, `SetCredential=` y `EnvironmentFile=` en [systemd.exec(5)](https://manpages.debian.org/trixie/systemd/systemd.exec.5.en.html) y de [System and Service Credentials](https://systemd.io/CREDENTIALS/), que también explica `%d`. Las dos solo se enlazan. Que el disco cifrado protege con el equipo apagado y no una vez que arrancó, de §3.2 de [SP 800-111](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-111.pdf), de Karen Scarfone, Murugiah Souppaya y Matt Sexton (NIST), [dominio público en Estados Unidos](https://www.nist.gov/open/license#techpubs); cambios: traducción y resumen. Es de 2007: vale por la idea. El caso es propio.
