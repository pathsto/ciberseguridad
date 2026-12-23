# La nota sobre la regla de las recetas

Caso ficticio. Una escuela de pastelería guarda sus recetas en una base. Alguien escribió una regla que avisa cuando se borran recetas poco después de un cambio de permisos en el mismo equipo. Esta es la regla, tal como corre en SQLite:

```sql
SELECT b.id
FROM eventos AS b
WHERE b.accion = 'borrar' AND b.objeto = 'recetas' AND b.repite IS NULL
  AND b.actor NOT IN ('limpieza', 'copias')
  AND EXISTS (
      SELECT 1 FROM eventos AS p
      WHERE p.accion = 'cambiar permiso'
        AND p.equipo = b.equipo
        AND strftime('%s', b.hora) - strftime('%s', p.hora) BETWEEN 1 AND 300
  );
```

Un dato que falta se guarda como `NULL`. La regla tiene seis pruebas, y las seis pasan. Cada una parte de un cambio de permisos a las 10:00:00 en el equipo `cocina` y agrega un solo borrado:

| Prueba | Hora | Equipo | Actor | Objeto | ¿Avisa? |
| --- | --- | --- | --- | --- | --- |
| P1 | 10:04:00 | cocina | vera | recetas | Sí |
| P2 | 10:15:00 | cocina | vera | recetas | No |
| P3 | 10:04:00 | oficina | vera | recetas | No |
| P4 | 10:04:00 | cocina | limpieza | recetas | No |
| P5 | 10:04:00 | cocina | vera | turnos | No |
| P6 | 9:58:00 | cocina | vera | recetas | No |

La nota que acompaña la regla suena segura. **Tres de sus nueve afirmaciones están equivocadas.**

> 1. Un borrado a los 300 segundos justos del cambio de permisos avisa.
> 2. Un borrado en el mismo segundo que el cambio de permisos no avisa.
> 3. Un borrado sin actor anotado avisa, porque no es de ninguna de las dos cuentas exceptuadas.
> 4. Si la línea de un borrado llega dos veces y la segunda tiene `repite`, sale un solo aviso.
> 5. Si hubo dos cambios de permisos en los cinco minutos anteriores, el borrado sale dos veces.
> 6. Si alguien saca la condición del equipo, P3 empieza a avisar y las pruebas lo descubren.
> 7. Si alguien cambia el 300 por 120, alguna de las seis pruebas falla.
> 8. Si alguien cambia el 300 por 600, alguna de las seis pruebas falla.
> 9. Que las seis pruebas pasen no dice cuántos avisos va a dar en una semana.

Para cada afirmación, decidí si se sostiene. Para cada equivocada, escribí **la evidencia que la refuta** (una parte de la consulta o un renglón de la tabla) y **la prueba mínima** que lo mostraría: qué evento cargarías y qué esperás ver. Para las otras, escribí qué las sostiene.
