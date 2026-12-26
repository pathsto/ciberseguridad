# La noticia: la pieza que hace las copias se queda sin arreglos

**Todo es ficticio.** Hoy es lunes 11 de enero de 2027 en el caso.

`copias/copiar.py` no nació en la asociación. Simón lo bajó, hace años, de la página de una persona que lo publica gratis. Hoy esa página dice:

> El 31 de enero de 2027 dejo de mantener este programa. No voy a mandar más arreglos. Que yo sepa, anda bien.

## Lo que tenés

- El `copiar.py` de tu copia ya no es igual al publicado: en la etapa 3 lo cambiaste, y ese arreglo quedó solo en tu proyecto.
- No se conoce ninguna falla en la versión publicada.
- El programa usa una sola pieza de afuera, el módulo `sqlite3` de Python. Python y SQLite siguen recibiendo arreglos.
- `copiar` y `abrir_copia`, en `conexion.json`, dicen qué programas se corren. Si cambiás de programa, cambiá esa línea y las pruebas usan el nuevo.

## Qué se puede hacer con 8 horas

| Medida | Horas | Qué es |
| --- | --- | --- |
| `revisar-la-copia` | 2 | Un programa aparte que abre la última copia y avisa si no sirve |
| `hacerla-propia` | 4 | Quedarse con `copiar.py`: anotar de dónde salió, qué cambiaste, quién lo mantiene y qué mirar cuando cambie Python |
| `reemplazarla` | 6 | Escribir otro programa y dejar de usar este |
| `seguir-igual` | 0 | Esperar sin cambiar nada, con fecha para volver a mirarlo |
| `revisar-todo` | 2 | Correr todo otra vez y corregir los papeles. **Va siempre** |

Una medida tuya vale si justificás su costo en la parte 2 de `decision.md`, con su nombre.

## Lo que no se sabe

- Si alguien va a seguir manteniendo el programa.
- Si alguna vez apareció una falla y se arregló sin contarlo.
- Cuándo cambia algo de Python o de SQLite que lo rompa.
