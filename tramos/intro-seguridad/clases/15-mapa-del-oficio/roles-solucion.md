# Referencia: los roles de Grafo Sur

**Caso ficticio.**

| | NICE | ECSF | Qué lo decide |
|---|---|---|---|
| **a** | Systems Administration | Cybersecurity Implementer, **en parte** | NICE nombra cuentas, backups y recuperación. ECSF cubre configurar de forma segura, no administrar servidores en general |
| **b** | Vulnerability Analysis | Penetration Tester | En NICE es una tarea (T1091) dentro de un rol más amplio. En ECSF es el centro del perfil |
| **c** | Incident Response | Cyber Incident Responder | «Responder a incidentes» está en los dos |
| **d** | Defensive Cybersecurity | Cyber Incident Responder | NICE separa mirar los avisos (T1348) de atender el incidente. ECSF pone las dos cosas en un perfil: «vigila» y «atiende» |
| **e** | Security Control Assessment | Cybersecurity Auditor | «Independiente» aparece en los dos. El encargo dice que quien revisa no instaló ni administró nada |
| **f** | **Ninguno de la hoja, completo.** Se acerca Systems Security Management (T1586) | Cybersecurity Risk Manager | Ese rol de NICE gestiona la seguridad en general; evaluar riesgos es una de sus tareas |
| **g** | Cybersecurity Instruction | Cybersecurity Educator | «Capacitación» está en los dos |
| **h** | Secure Software Development, **en parte** | **Ninguno, completo.** Se acerca Cybersecurity Architect | En NICE modelar amenazas es una tarea (T1320) de quien programa. En ECSF diseñar un sistema seguro es del Architect, pero su lista no nombra el modelado de amenazas. Otro perfil sí: mirá «Otras respuestas» |

**Claros en las dos listas: c, d, e y g**, y b si aceptás que en NICE es solo una tarea. Los otros tres piden «en parte» o «ninguno». Si habías predicho ocho, esperabas dos listas iguales.

## Renata

Hace tareas de **tres** roles de NICE (Systems Administration, Defensive Cybersecurity, Cybersecurity Instruction) y de **tres** perfiles de ECSF (Implementer en parte, Cyber Incident Responder, Educator).

A la gerenta: «No se deduce de acá. Un rol agrupa tareas; una persona puede cubrir varios. Para saber si falta gente hay que mirar cuánto tiempo lleva cada tarea y cuáles no hace nadie».

## Dos comparaciones posibles

- **c y d.** En NICE son dos roles; en ECSF, un perfil. *Incident Response y Cyber Incident Responder se parecen en atender incidentes; el de NICE deja en otro rol el análisis diario de los avisos.*
- **b.** *Vulnerability Analysis y Penetration Tester se parecen en probar con permiso; el perfil europeo no nombra otras tareas del rol de NICE, como evaluar si la política de seguridad sigue las directivas de la organización (T1070).*
- **f.** *Systems Security Management y Cybersecurity Risk Manager se parecen en evaluar riesgos; el primero gestiona además la seguridad de todos los días.*

## Otras respuestas

| Si pusiste | Mirá esto |
|---|---|
| **b** en Incident Response | Nadie está atacando: es una prueba acordada |
| **b** en Software Security Assessment | También vale. No está en la hoja, pero sí en la segunda lectura: su T1359 es hacer pruebas de penetración, y una tienda es un programa. La T1091 habla de la red de una organización |
| **d** en Incident Response | También vale «en parte»: detectar actividad rara figura en los dos roles. La descripción que habla de las herramientas de defensa es la otra |
| **e** en Systems Security Management | Ese rol gestiona. Quien firma este informe no puede haber gestionado lo que revisa |
| **e** en Vulnerability Analysis | Defendible en parte: compara con una política. Lo que decide es «independiente», que está en la descripción del otro rol |
| **f** en Executive Cybersecurity Leadership | Defendible en parte: entre sus tareas también está evaluar riesgos (T1586). Llevar la lista todos los días no es lo que dice su descripción |
| **h** en Cybersecurity Risk Manager | Defendible en parte: identifica amenazas de los sistemas. Escribí qué deja afuera: el diseño de la tienda |
| **h** en Cyber Threat Intelligence Specialist | Defendible en parte: una de sus tareas es ayudar a modelar amenazas con lo que sabe de los atacantes. Escribí qué deja afuera: el diseño de la tienda y recorrer su diagrama |
| **h** en Cybersecurity Architecture (NICE) | Defendible en parte: trabaja antes de programar, sobre el diseño. La tarea de modelar amenazas (T1320) figura en otros dos roles |
| **h** en Software Security Assessment | También vale en parte. No está en la hoja, pero sí en la segunda lectura: es el otro rol que tiene T1320 |

Tu respuesta puede ser distinta y estar bien si citás la parte de la descripción que la sostiene.
