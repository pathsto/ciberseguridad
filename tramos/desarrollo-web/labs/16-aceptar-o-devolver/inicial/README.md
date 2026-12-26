# Los arreglos de la cooperativa / The cooperative's repairs

Caso ficticio, con datos inventados. / Fictional case, with made-up data.

## Ponerla en marcha / Getting it running

Python 3.10 o posterior. En Windows: `py -m venv .venv` y `.venv\Scripts\activate`.
Python 3.10 or later. On Windows: `py -m venv .venv` and `.venv\Scripts\activate`.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest
python -m flask --app app crear-base
python -m flask --app app run --host 127.0.0.1 --port 8066
```

`crear-base` muestra una vez las contraseñas de `vera`, `omar` y `taller`. / shows the passwords once.

## Cuando cambia el código / When the code changes

Si ya tenés `arreglos.db`, cerrá el servidor y corré `migrar` antes de volver a levantarlo.
If you already have `arreglos.db`, close the server and run `migrar` before starting it again.

```sh
python -m flask --app app migrar
```

## Lo que falta / What's missing

No la abras a otras personas: faltan HTTPS y una defensa completa contra CSRF.
Don't open it to other people: HTTPS and a full defence against CSRF are missing.
