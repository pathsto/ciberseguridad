# Ciberseguridad para un mundo de agentes

**Cybersecurity for a world of agents: an open, free learning path of [Paths To](https://pathsto.org), in Spanish and English.** · **Un camino de aprendizaje abierto y gratuito de [Paths To](https://pathsto.org), en español y en inglés.**

Este repo guarda todo el material del camino: el plan, los tramos, las clases, los laboratorios y los desafíos. El sitio lo lee de acá y lo muestra en [pathsto.org/ciberseguridad](https://pathsto.org/ciberseguridad/). Para sumarte, mirá [CONTRIBUTING.md](CONTRIBUTING.md).

Está en construcción. Ya están el plan del camino, las 16 clases de [Introducción a la seguridad](tramos/intro-seguridad/), las 16 de [Arquitectura](tramos/arquitectura-so/) y las 16 de [Redes de datos](tramos/redes/). Las clases están publicadas. Ninguna persona las revisó todavía; si encontrás un error, avisanos.

The classes are published. No one has reviewed them yet; if you find a mistake, let us know.

## Qué hay

- `camino.json`: los 27 tramos y el proyecto final, con su orden y sus correlativas.
- `tramos/<id>/`: una carpeta por tramo, con su plan (`tramo.json`), sus recursos externos (`recursos.json`), sus clases, sus laboratorios y sus desafíos. Un ejemplo es `tramos/intro-seguridad/`.
- Los tramos comunes, que sirven también para otros caminos, están en [pathsto/base](https://github.com/pathsto/base): Pensamiento crítico, Programación, Lógica, Escritura, Probabilidad y Modelos de IA. `camino.json` los nombra con su paso y sus correlativas y `"desde": "pathsto/base"`, y su material se propone en ese repo. Lo que avances en ellos cuenta también en los otros caminos que los usen.
- [COMO-ARMAR-UNA-CLASE.md](COMO-ARMAR-UNA-CLASE.md): las reglas para sumar o mejorar una clase. Cualquiera puede proponer una por pull request.
- [DESAFIOS.md](DESAFIOS.md): qué es un desafío, cómo se arma y cómo lo validás. Los desafíos son para practicar y no frenan nada.
- `desafiar.sh`: genera una instancia de un desafío en tu máquina y la verifica, por ejemplo `bash desafiar.sh tramos/intro-seguridad/desafios/01-auditar-taller`.

## Cómo se termina un tramo · How to finish a stage

Cada tramo se termina sin depender de nadie. En `tramos/<id>/evaluacion/` hay un prompt para validar tu proyecto con tu propio asistente, o una lista para hacerlo a mano. Introducción a la seguridad y Arquitectura traen además los casos y la lista para corregirte. Decidís vos.

You can finish every stage without depending on anyone. In `tramos/<id>/evaluacion/` there is a prompt to validate your project with your own assistant, or a checklist to do it by hand. Introduction to security and Architecture also have the cases and the checklist to mark yourself. You decide.

## Validar el contenido en tu máquina

Necesitás Git y Node 22.23.4 o más nuevo. La app y la base de tramos comunes se clonan al lado de este repo:

```sh
git clone https://github.com/pathsto/ciberseguridad
git clone https://github.com/pathsto/base
git clone https://github.com/pathsto/app
cd app && npm ci
npm run validar -- ../ciberseguridad     # tiene que terminar en «Contenido válido»
npm run traducir -- ../ciberseguridad    # qué falta traducir o quedó viejo, con la huella a anotar
npm run dev -w site                      # el sitio en http://localhost:4321
```

Un laboratorio se prueba de punta a punta igual que en el CI, con un usuario común (no root): `.github/probar-lab.sh tramos/intro-seguridad/labs/01-que-se-protege linux`, o `docker` en lugar de `linux` si tiene `Dockerfile`, para correrlo en Docker y sin red. Un desafío se genera y se verifica con `bash desafiar.sh tramos/intro-seguridad/desafios/01-auditar-taller`. El CI de la app valida el `main` de este repo.

En cada pull request y en cada push a `main`, GitHub Actions valida todo el contenido con el validador de la app, con el `main` de `app` y de `base`, y controla que no cambie ni se borre una versión de una evaluación ya publicada. En cada pull request corre solo los laboratorios y desafíos que cambiaron, más los laboratorios que leen una clase que cambió. Corre todos si el cambio toca `.github/`, `desafiar.sh` u otro archivo que cualquiera podría usar, o si no puede comparar con la base. En cada push a `main` corre siempre todos y, si pasa todo, el último trabajo de [Validación](.github/workflows/validacion.yml) le pide a Cloudflare que rearme pathsto.org. También se puede pedir a mano, sin correr las pruebas: Actions → [Avisar al sitio](.github/workflows/avisar-al-sitio.yml) → Run workflow, en `main`. La lista elegida y el motivo están en el resumen de cada corrida; la regla, en [`.github/elegir-pruebas.sh`](.github/elegir-pruebas.sh).

On each pull request and each push to `main`, GitHub Actions validates all the content with the app's validator, using the `main` of `app` and `base`, and checks that no published version of an assessment has changed or been removed. On each pull request it runs only the labs and challenges that changed, plus the labs that read a class that changed. It runs all of them if the change touches `.github/`, `desafiar.sh` or another file any of them could use, or if it cannot compare with the base. Every push to `main` always runs all of them and, if everything passes, the last job of [Validación](.github/workflows/validacion.yml) asks Cloudflare to rebuild pathsto.org. You can also ask by hand, without running the tests: Actions → [Avisar al sitio](.github/workflows/avisar-al-sitio.yml) → Run workflow, on `main`. The chosen list and the reason are in the summary of each run; the rule is in [`.github/elegir-pruebas.sh`](.github/elegir-pruebas.sh).

## Cómo contribuir · Contributing

Cualquiera puede proponer una clase, una corrección, una traducción o una fuente verificada por pull request. Empezá por [CONTRIBUTING.md](CONTRIBUTING.md), que enlaza las guías de este repo y la [lista de primeras tareas](https://github.com/pathsto/.github/blob/main/docs/primeras-tareas.md).

Anyone can propose a class, a fix, a translation or a checked source by pull request. Start with [CONTRIBUTING.md](CONTRIBUTING.md).

## Reglas del camino

- Solo se ataca lo propio o lo que tiene autorización escrita.
- Lo primero se hace a mano: de memoria, sin ayuda y con tus palabras. Los agentes entran después, para escalar lo que ya sabés hacer.
- Todo resultado lleva su evidencia.
- El material se arma con fuentes que existen y se citan. Lo que no tiene fuente no va.

## Licencia

El contenido es [CC BY-SA 4.0](LICENSE). Los recursos externos conservan su propia licencia.
