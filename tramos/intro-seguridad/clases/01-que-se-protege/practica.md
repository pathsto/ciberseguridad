# ¿De qué depende tu inventario?

**Para el laboratorio del paso 5 necesitás Linux o macOS.**

**Ayuda permitida:** sin ayuda. Es la primera vez que hacés esto: trabajalo de memoria y con tus palabras. Usá un perfil ficticio o nombres genéricos. No pegues secretos, números de cuenta, datos de terceros ni capturas de tus cuentas. Estimación: 160 minutos sin instalación.

## 1. Ubicá doce activos (40 min)

Anotá al menos doce activos. Recorré las cinco familias de la lectura. Incluí la conexión del asistente ficticio del segundo bloque. Justificá qué permiso necesita para resumir y cuál retirarías. Separá original de duplicados.

> **Fuente:** adaptación de [Su plan de seguridad](https://ssd.eff.org/es/module/avaliando-seus-riscos), de Electronic Frontier Foundation, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: se fijó una cantidad para practicar y se agregó el alcance de conexiones.

> **Fuente:** adaptación de [Realiza copias de seguridad y recupérate de las pérdidas de información](https://securityinabox.org/es/files/backup/), de Security-in-a-Box, Front Line Defenders, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: se incorporó la ubicación al inventario de activos.

## 2. Estimá el impacto por propiedad (40 min)

Usá bajo, moderado y alto según las consecuencias de la lectura. Justificá cada nivel en pocas palabras; si no sabés algo, dejalo como incógnita. Ejemplo ficticio:

| Activo y familia | Ubicación | C | I | A | Recuperación |
|---|---|---|---|---|---|
| Tarifario público, información | Pantalla | No aplica: se publica | Moderado: genera presupuestos a pérdida | Bajo: hay una hoja vigente | Reponer desde la hoja |

> **Solo consulta:** [FIPS 199: Standards for Security Categorization of Federal Information and Information Systems](https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.199.pdf), NIST. Contrastá las escalas de impacto y el ejemplo público en las páginas 1 a 3.

## 3. Seguí las flechas (20 min)

Dibujá las dependencias, marcando requisitos simultáneos y alternativas. Elegí hasta tres llaves maestras y justificá su alcance. Elegí una relación «A permite recuperar B» (en el dibujo, B → A). Antes de probarla, anotá qué esperás perder. Tachá A y recorré cada alternativa para B: ¿sigue disponible a tiempo o también dependía de A? Compará con tu predicción. Buscá un ciclo y un activo sin recuperación conocida. Si no hay, explicá cómo lo comprobaste.

## 4. Elegí un cambio (20 min)

Escribí un escenario de daño, una debilidad y una medida concreta. Explicá cuál es la propiedad que buscás proteger, cómo comprobarías la mejora y qué riesgo queda. No modifiques cuentas reales.

## 5. Auditá el taller ficticio (40 min)

Si todavía no tenés el camino, ejecutá `git clone https://github.com/pathsto/ciberseguridad.git` y después `cd ciberseguridad`. Desde la raíz, seguí el [instructivo del laboratorio](https://github.com/pathsto/ciberseguridad/tree/main/tramos/intro-seguridad/labs/01-que-se-protege) en `tramos/intro-seguridad/labs/01-que-se-protege/README.md`. El archivo `SHA256SUMS` contiene los hashes (huellas del contenido) de antes del incidente.

Identificá un cambio no autorizado, un permiso excesivo y una copia ilegible. Un mismo CSV puede aparecer dos veces. Editá `trabajo/respuestas.txt` desde tu máquina. Antes de mirar cada salida, anotá qué esperás ver. Por cada hallazgo registrá el comando, la salida relevante, qué demuestra, qué no demuestra y cualquier diferencia con tu predicción. Si la copia correspondiente se abre, compará su contenido con el actual. Si no, explicá qué no podés reconstruir.

Antes de correr `bash check.sh`, escribí qué resultado esperás y en qué pruebas te basás. Compará la salida con tu predicción y explicá las diferencias. Antes de abrir la solución, anotá qué decisión esperás que coincida; después contrastá los motivos.

Entregá el inventario resumido, las flechas, la decisión y las evidencias, sin datos personales.
