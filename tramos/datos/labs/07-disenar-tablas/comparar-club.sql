-- Compara la planilla con la vista unida. No cambia nada.
.headers on
.mode column
SELECT (SELECT count(*) FROM planilla) AS en_planilla,
       (SELECT count(*) FROM unida)    AS en_unida;
.print
.print Faltan (están en planilla y no en unida):
SELECT recorrida, fecha, sitio, contacto, socio, nombre, telefono, tarea, trae FROM planilla
EXCEPT
SELECT recorrida, fecha, sitio, contacto, socio, nombre, telefono, tarea, trae FROM unida;
.print
.print Sobran (están en unida y no en planilla):
SELECT recorrida, fecha, sitio, contacto, socio, nombre, telefono, tarea, trae FROM unida
EXCEPT
SELECT recorrida, fecha, sitio, contacto, socio, nombre, telefono, tarea, trae FROM planilla;
.print
.print Fin de la comparación.
