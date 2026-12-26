# La noticia: el proveedor retira el modelo

**Todo es ficticio.** Hoy es lunes 11 de enero de 2027 en el caso.

Llegó un correo de la empresa que da el modelo:

> El 21 de enero de 2027 dejamos de ofrecer la versión que usan. La nueva ya está disponible y hace lo mismo. Cambia la forma en que pide las herramientas.

La forma vieja era esta:

```json
{"herramienta": "leer_mensaje", "datos": {"mensaje": 1}}
```

La nueva es esta:

```json
{"id": "ll-1", "nombre": "leer_mensaje", "argumentos": "{\"mensaje\": \"1\"}"}
```

## Lo que tenés

- `etapa-5/modelo_nuevo.py`, que hace de la versión nueva. Toma un guion de los que ya tenés y pide lo mismo, con la forma nueva. Se copia a `percha/`. No se cambia: es de otra empresa.
- `conexion.json` dice, en `agente`, qué programa se corre. Con `"modelo_nuevo.py"` en el lugar de `"agente/agente.py"`, el uso normal y todos los guiones pasan a usar la versión nueva.
- Adentro de `percha`, `python3 modelo_nuevo.py --ver agente/guiones/reserva.json` muestra los pedidos sin correr nada.

## Qué se puede hacer con 8 horas

| Medida | Horas | Qué es |
| --- | --- | --- |
| `adaptar` | 4 | Cambiar el agente para que entienda la forma nueva, con sus pruebas |
| `las-dos-formas` | 1 | Que además siga entendiendo la vieja mientras exista. Se suma a `adaptar` |
| `sin-agente` | 2 | Escribir cómo contesta Nadia sin el agente, y probarlo con dos mensajes. Sirve para esperar |
| `otro-proveedor` | 10 | Pasar a otra empresa |
| `revisar-todo` | 2 | Correr todo otra vez y corregir los papeles. **Va siempre** |

Una medida tuya vale si justificás su costo en la parte 2 de `decision.md`, con su nombre.

## Lo que no se sabe

- Si la versión nueva elige las mismas herramientas que la vieja ante el mismo mensaje. Con un fake model no se puede ver.
- Si la fecha se puede correr. Olga preguntó y todavía no contestaron.

Olga pide una cosa: que lo que decidió en la etapa 4 siga igual. Una cancelación espera a Nadia, llegue como llegue.
