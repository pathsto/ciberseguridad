-- Compara la planilla con la vista unida. No cambia nada.
.headers on
.mode column
SELECT (SELECT count(*) FROM planilla) AS en_planilla,
       (SELECT count(*) FROM unida)    AS en_unida;
.print
.print Faltan (están en planilla y no en unida):
SELECT venta, fecha, socio, nombre, articulo, detalle, precio, cantidad FROM planilla
EXCEPT
SELECT venta, fecha, socio, nombre, articulo, detalle, precio, cantidad FROM unida;
.print
.print Sobran (están en unida y no en planilla):
SELECT venta, fecha, socio, nombre, articulo, detalle, precio, cantidad FROM unida
EXCEPT
SELECT venta, fecha, socio, nombre, articulo, detalle, precio, cantidad FROM planilla;
.print
.print Fin de la comparación.
