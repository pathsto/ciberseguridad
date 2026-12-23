# Una raíz, una intermedia y un reloj

Caso ficticio. Una liga de palomas mensajeras certifica los relojes que firman las planillas. Sirve para predecir qué certificados pasan, ver qué cambia cuando se revoca uno y completar el programa que decide. Son solo archivos en tu computadora: no abre conexiones ni servidores.

Necesitás Linux o macOS, Bash y **OpenSSL 3.0 o posterior**. No hacen falta permisos especiales, cuentas ni internet. Si no lo tenés, la práctica trae salidas guardadas y se hace entera con ellas.

## Los archivos

| Archivo | Qué hace |
| --- | --- |
| `limites.cnf` | Los límites que escribe cada autoridad en lo que firma. Leelo primero. |
| `crear.sh` | Crea `raiz`, `norte` y `reloj-07` en la carpeta `trabajo`. |
| `emitir.sh` | Una clave firma un certificado nuevo. No pregunta si tiene permiso. |
| `revocar.sh` | Una autoridad anota que revocó un certificado. No publica nada. |
| `publicar.sh` | Una autoridad firma su lista de revocación, que vale 7 días. |
| `aceptar.sh` | Decide si la mesa acepta un reloj. Le falta mirar las listas: eso lo escribís vos. |
| `check.sh` | Le presenta nueve casos nuevos a tu `aceptar.sh` y dice cuáles revisar. |
| `comun.sh` | Lo que comparten los demás. No hace falta cambiarlo. |

`probar.sh` es para quien mantiene la clase y resuelve la práctica: no lo abras antes de terminar.

## Las claves

Son de la curva P-384. La usamos por ahora, porque muchas versiones de OpenSSL todavía no traen ML-DSA. No es poscuántica: habrá que reemplazarla.

`trabajo` tiene claves privadas sin cifrar, para que el laboratorio sea corto. Son de prueba, y solo tu usuario puede leerlas. No las uses para nada más, no las subas a ningún lado y no agregues estas autoridades a tu sistema ni a tu navegador. Al terminar, borrá la carpeta.

## Si algo falla

- **`openssl version` dice `LibreSSL`**: es el que trae macOS y no sirve. Si usás Homebrew, puede que ya tengas el otro. Probá con este comando, que vale para esa terminal, y volvé a mirar la versión: `export PATH="$(brew --prefix openssl@3)/bin:$PATH"`. Si sigue igual, usá las salidas guardadas.
- **`openssl` no se encuentra**: en Debian y Ubuntu es el paquete `openssl`. Si no podés instalarlo, usá las salidas guardadas.
- **En Windows**: no lo probamos. Si ya tenés WSL, seguí los pasos de Linux ahí adentro. Si no, usá las salidas guardadas.
- **«Ya hay autoridades en trabajo/»**: ya corriste `crear.sh`. Seguí con el próximo paso, o borrá la carpeta `trabajo` y empezá de nuevo.
- **«Ya hay un certificado…»**: ese nombre está usado. Si repetís la práctica, borrá `trabajo` y corré `crear.sh`.
- **`Could not open file`** al verificar: el nombre del archivo está mal escrito, no estás en la carpeta del laboratorio, o hay opciones después del certificado.
- **«aceptar.sh tiene un error de escritura»**: el mensaje dice en qué renglón. Lo más común es una comilla sin cerrar.

## Mantenimiento

`bash probar.sh` hace la práctica de punta a punta en una carpeta temporal, que borra al salir. Prueba el verificador con soluciones que cumplen y con versiones inseguras. Usa el `openssl` que encuentre primero.
