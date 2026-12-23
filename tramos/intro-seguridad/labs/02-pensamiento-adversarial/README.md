# Imprenta ficticia: preparar una ronda

Usá Linux o macOS con Bash, herramientas habituales de Unix y `sha256sum` o `shasum`. Desde esta carpeta, como usuario común:

```sh
bash preparar.sh
```

No necesitás conexión. Se crean cuatro copias sintéticas en `trabajo/copias/`, dos registros y un formulario. No uses cuentas reales. Los permisos se miden sobre tus copias; la carpeta privada y las cuentas ficticias evitan tener que compartirlas. Si aparecen datos ajenos o la carpeta no es la esperada, pará.

1. Volvé a la práctica. Guardá los cuatro hashes completos (las huellas del contenido) en `trabajo/antes.txt` y `trabajo/despues.txt`, fuera de `copias/`. Comparalos por nombre. No edites los CSV, los registros ni el sello. El verificador espera solo las cuatro listas en `copias/`, sin enlaces simbólicos.
2. Anotá tu predicción y ejecutá `bash check.sh`. Corregí en la misma ronda. Para otra, trasladá primero toda la carpeta `trabajo/` a un lugar privado fuera del repositorio.
3. Para mantener el laboratorio, `bash probar.sh` crea y resuelve una ronda aparte en una carpeta temporal.

## Opción con Docker

La construcción inicial requiere conexión. Para trabajar sin red después, desde esta carpeta con un directorio de trabajo nuevo:

```sh
docker build -t pathsto-imprenta .
mkdir -m 700 trabajo
docker run --rm -it --network none --user "$(id -u):$(id -g)" -v "$PWD/trabajo:/imprenta/trabajo" pathsto-imprenta
```

Con Docker sin privilegios de administrador (rootless), omití `--user "$(id -u):$(id -g)"`. Dentro del contenedor ejecutá `bash preparar.sh` y seguí la misma práctica. Al salir con `exit`, quedan los archivos en la carpeta local.
