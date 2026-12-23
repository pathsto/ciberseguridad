-- Une cada préstamo con su socio por el nombre anotado, no por el número.
SELECT p.id, p.equipo, p.anotado, s.numero, s.nombre
FROM prestamos AS p
JOIN socios AS s ON p.anotado = s.nombre
ORDER BY p.id, s.numero;
