# El aviso con otra fecha (30 min)

**Ayuda permitida: sin ayuda.** Usá tus notas y las lecturas. Antes de abrir la solución, escribí todo.

**Caso ficticio.** Un club de remo tiene un agente que manda avisos. El miércoles 11 de noviembre de 2026 a las 8:00, UTC−3, les escribió a los 300 socios que la asamblea era el sábado 14. Era el sábado 21. Hay que contestar dos preguntas:

- **A.** ¿Qué texto tenía cargado el agente cuando mandó el aviso?
- **B.** ¿De dónde salió la fecha equivocada?

**Lo que se sabe**

1. El jueves 12 a las 9:00, UTC−3, Lucía, de Secretaría, bajó `aviso-cargado.txt` del sistema del agente. Dice «sábado 14». A las 9:05 calculó el hash y lo anotó en su cuaderno.
2. El lunes 16 a las 10:00 lo recalculó. Coincide.
3. El sistema del agente anota todos los cambios de ese texto, y desde el club no se puede borrar ni corregir esa lista. El último cambio es del 11 de noviembre, 10:40 UTC, con la cuenta `secretaria`. No hay ninguno posterior.
4. Quien cargó el texto cuenta que sacó la fecha de un mensaje que Martín, el entrenador, dejó en el contestador del club. El mensaje sigue ahí y dice «sábado 14».
5. La fecha la decidió la presidenta. Se la mandó a Martín en un mensaje, de teléfono a teléfono. No quedó en ningún otro lado.

**La regla del club.** Lucía puede juntar lo que está en los sistemas del club. Lo que está en el teléfono o la cuenta de una persona necesita una autorización escrita de la comisión, aunque sea un solo mensaje.

**La hoja de Lucía**

| Qué | Cuándo | Quién |
| --- | --- | --- |
| `aviso-cargado.txt` | 12/11, 9:00 | Bajado por Lucía |
| Pendrive con ese archivo | Viernes | Para la comisión |

**Lo que proponen juntar**

- **a.** El mensaje de voz de Martín que quedó en el contestador del club.
- **b.** El registro del servidor de correo de todo noviembre, con 40.000 renglones. «Total, es técnico».
- **c.** El mensaje de la presidenta a Martín.
- **d.** Una copia de la lista de los 300 socios, para mandarles la corrección. El agente ya tiene esa lista y puede mandarla.

Escribí:

1. qué cubre el hash que coincide y qué no;
2. la respuesta a la pregunta A, con la evidencia que la sostiene;
3. una decisión para a, b, c y d, con su razón, y quién accede y cuándo se borra lo que corresponda;
4. qué le falta a cada renglón de la hoja de Lucía.

**Si en el punto 2 te da que el texto cambió después del aviso**, volvé a mirar los husos.
