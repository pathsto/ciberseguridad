# Lo que instalás también es tu aplicación

El laboratorio de la clase 14 de Seguridad web y de aplicaciones: un programa chico que escribe presupuestos, con cuatro paquetes inventados. Necesitás Python 3.10 o posterior, con `venv`. No hace falta `sudo`, ni Flask, ni conexión para instalar. El caso, las personas y los paquetes son ficticios.

1. Copiá `inicial/` a una carpeta tuya, por ejemplo `taller14`, y trabajá ahí.
2. La práctica dice qué hace cada archivo. La falla está en `requirements.txt`: tiene versiones y no tiene hashes.
3. Instalá siempre con `--no-index`, en un entorno virtual. El 26 de diciembre de 2026 esos nombres no estaban en PyPI, y alguien podría registrarlos después.
4. `sh check.sh CARPETA` revisa tu `requirements.txt` y tus pruebas. Sin `sh`, por ejemplo en Windows: `py comprobar.py CARPETA`.

`paquetes/` tiene los wheels originales. `espejo/` tiene los mismos, con uno cambiado, que agrega un renglón al presupuesto y no hace nada más. Todos se arman con `fuentes/armar.py`, que da siempre los mismos bytes: el código que llevan adentro está en `fuentes/`.

El verificador trabaja en una carpeta temporal, sin conexión, y no toca tus entornos. Cada renglón empieza con `bien` o con `FALLA`:

- **El archivo de versiones:** se instala con `--require-hashes` desde los paquetes originales, y `taller-plantillas` queda en la versión corregida. Después cambia el contenido de cada paquete, de a uno, sin cambiarle la versión: pip lo tiene que rechazar. Si algún hash salió del espejo, avisa.
- **La aplicación y tus pruebas:** las dos hojas salen bien y tus pruebas pasan. Después pone de nuevo la falla del aviso A, con el número de la versión corregida: tiene que fallar alguna prueba. Una prueba que mira solo el número no se entera.

Un «Todo bien» no comprueba tus decisiones ni tu lista, y no dice que esos paquetes no tengan otras fallas.

Mantenimiento: `sh probar.sh` corre los comandos publicados en la clase, compara sus salidas y comprueba que `check.sh` acepte versiones correctas y rechace las que no cumplen. Tiene las respuestas: no lo uses de guía para el ejercicio.
