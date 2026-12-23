CREATE VIEW socios_sin_telefono AS
    SELECT numero, nombre FROM socios;

GRANT SELECT ON mapas TO aplicacion, lectura, agente;
GRANT SELECT, INSERT, UPDATE ON socios, pedidos TO aplicacion;
GRANT SELECT ON socios_sin_telefono, pedidos TO lectura, agente;
GRANT INSERT (mapa, socio) ON pedidos TO agente;
