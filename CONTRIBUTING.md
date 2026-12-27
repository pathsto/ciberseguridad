# Contribuir a Ciberseguridad · Contributing

[English below](#english)

Este repo sigue la [guía general de Paths To](https://github.com/pathsto/.github/blob/main/CONTRIBUTING.md#español): cómo elegir una tarea, trabajar en tu máquina, abrir el pull request y qué reglas sigue el contenido. Acá está lo propio de este camino.

## Las guías de este repo

- [COMO-ARMAR-UNA-CLASE.md](COMO-ARMAR-UNA-CLASE.md): la forma de una clase, de dónde sale el material, cómo se traduce, qué controla el validador y la lista de quien revisa.
- [DESAFIOS.md](DESAFIOS.md): qué es un desafío, cómo se arma, cómo se valida y el kit de evaluación de cada tramo.
- [Idiomas](https://github.com/pathsto/app/blob/main/docs/idiomas.md) y [formato](https://github.com/pathsto/app/blob/main/docs/formato.md), en el repo de la app.

Los tramos con `"desde": "pathsto/base"` en `camino.json` (Pensamiento crítico, Programación, Lógica, Escritura, Probabilidad y Modelos de IA) no están acá: sus clases se proponen en [pathsto/base](https://github.com/pathsto/base).

## Antes de abrir el pull request

Con la app y la base clonadas al lado de este repo (ver el [README](README.md#validarlo-en-tu-máquina)):

```sh
cd app
npm run validar -- ../ciberseguridad     # tiene que terminar en «Contenido válido»
npm run traducir -- ../ciberseguridad    # qué falta traducir, con la huella a anotar
```

Si tocaste un laboratorio, corré su prueba: `.github/probar-lab.sh <carpeta del laboratorio> linux` (o `docker`), con un usuario común. En el pull request, el CI corre el validador de la app sobre todo el contenido, y solo los laboratorios y desafíos que cambiaron; al entrar a `main`, todos. Si tu laboratorio lee archivos de su clase o de otra carpeta, escribí entero en su código el nombre de esa carpeta (`clases/03-switch-y-arp`), sin enlaces simbólicos: así el CI también lo corre cuando cambian esos archivos.

## Reglas propias del camino

- **Solo se ataca lo propio o lo que tiene autorización escrita.** Ninguna práctica apunta a sistemas de terceros; las plataformas externas solo se enlazan.
- Los laboratorios corren en la máquina de quien estudia, sin exponer nada a internet, con su `README.md`, su `check.sh` y su `probar.sh`.
- Los tramos que estudian modelos y agentes siempre tienen una alternativa gratuita: un modelo abierto que corre local o salidas ya guardadas.

---

## English

This repository follows the [Paths To contribution guide](https://github.com/pathsto/.github/blob/main/CONTRIBUTING.md#english). The guides above are in Spanish, the language the material starts from: [COMO-ARMAR-UNA-CLASE.md](COMO-ARMAR-UNA-CLASE.md) (how to build a class, translate it and review it) and [DESAFIOS.md](DESAFIOS.md) (how to build a challenge). Shared stages are proposed in [pathsto/base](https://github.com/pathsto/base).

Before opening a pull request, run `npm run validar -- ../ciberseguridad` from the app (cloned next to this repository, with `base`): it must end with `Contenido válido`. If you changed a lab, run `.github/probar-lab.sh <lab folder> linux` (or `docker`) as a regular user. On the pull request, CI runs the app's validator on all the content, and only the labs and challenges that changed; once it reaches `main`, all of them. If your lab reads files from its class or from another folder, write that folder's full name in its code (`clases/03-switch-y-arp`), without symbolic links, so CI also runs the lab when those files change.

Only attack what is yours or what you have written permission to test: no practice targets third-party systems.
