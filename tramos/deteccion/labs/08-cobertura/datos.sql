-- Todo es inventado. La tabla eventos la arma cobertura.py; el resto está acá.
CREATE TABLE eventos (id TEXT PRIMARY KEY, hora TEXT, hora_llegada TEXT, fuente TEXT, equipo TEXT, actor TEXT,
    en_nombre_de TEXT, accion TEXT, objeto TEXT, resultado TEXT, origen TEXT, original TEXT, repite TEXT);
CREATE TABLE periodo (desde TEXT, hasta TEXT);
CREATE TABLE equipos (equipo TEXT PRIMARY KEY, que_es TEXT);
CREATE TABLE hipotesis (hipotesis TEXT PRIMARY KEY, fuente TEXT, que_pasaria TEXT);
CREATE TABLE alcance (hipotesis TEXT, equipo TEXT);
CREATE TABLE formas (hipotesis TEXT, forma TEXT, que_se_hace TEXT);
CREATE TABLE reglas (regla TEXT PRIMARY KEY, version INTEGER, hipotesis TEXT, que_busca TEXT);
CREATE TABLE pruebas (prueba TEXT PRIMARY KEY, fecha TEXT, regla TEXT, version INTEGER, equipo TEXT, forma TEXT,
    esperado TEXT, salio TEXT);

INSERT INTO periodo VALUES ('2026-12-09T00:00:00Z', '2026-12-10T00:00:00Z');

INSERT INTO equipos VALUES
    ('catalogo', 'servidor del catálogo y de los préstamos'),
    ('archivos', 'servidor de archivos'),
    ('respaldo', 'guarda las copias de los otros dos servidores'),
    ('puesto-1', 'computadora de la oficina, atiende al público'),
    ('puesto-2', 'computadora de la oficina'),
    ('puesto-3', 'computadora de la oficina'),
    ('movil-1', 'computadora del primer bibliobús'),
    ('movil-2', 'computadora del segundo bibliobús'),
    ('movil-3', 'computadora del tercer bibliobús');

INSERT INTO hipotesis VALUES
    ('H01', 'ingresos', 'alguien usa una cuenta que no es suya'),
    ('H02', 'ingresos', 'una cuenta común consigue permisos de administración'),
    ('H03', 'ingresos', 'alguien usa «mostrador» fuera del horario de atención'),
    ('H04', 'flujos', 'un equipo manda afuera mucho más de lo habitual'),
    ('H05', 'flujos', 'un equipo recorre los demás buscando servicios'),
    ('H06', 'base', 'alguien borra deudas o préstamos por su cuenta'),
    ('H07', 'base', 'alguien se lleva la lista completa de lectores'),
    ('H08', 'agente', '«asistente-catalogo» usa su permiso fuera de la tarea'),
    ('H09', 'agente', '«asistente-catalogo» obedece una orden de un texto ajeno'),
    ('H10', 'ingresos', 'alguien borra las copias o apaga «copias»');

-- Dónde podría pasar cada una.
INSERT INTO alcance SELECT hipotesis, equipo FROM hipotesis, equipos WHERE hipotesis IN ('H01', 'H02', 'H04', 'H05');
INSERT INTO alcance VALUES
    ('H03', 'puesto-1'), ('H03', 'movil-1'), ('H03', 'movil-2'), ('H03', 'movil-3'),
    ('H06', 'catalogo'), ('H06', 'respaldo'), ('H07', 'catalogo'), ('H07', 'respaldo'),
    ('H08', 'catalogo'), ('H08', 'puesto-1'), ('H08', 'puesto-2'), ('H08', 'puesto-3'),
    ('H09', 'catalogo'), ('H09', 'puesto-1'), ('H09', 'puesto-2'), ('H09', 'puesto-3'),
    ('H10', 'catalogo'), ('H10', 'archivos'), ('H10', 'respaldo');

INSERT INTO formas VALUES
    ('H01', 'intentos', 'falla varias veces y al final entra'),
    ('H01', 'a-la-primera', 'entra sin fallar, con una contraseña que ya conoce'),
    ('H01', 'sesion-abierta', 'usa la sesión que otra persona dejó abierta, sin ingresar'),
    ('H02', 'sudo', 'corre con sudo algo que su cuenta no tenía permitido'),
    ('H02', 'grupo', 'queda sumada al grupo que administra'),
    ('H03', 'en-el-equipo', 'entra frente a la computadora'),
    ('H03', 'a-distancia', 'entra desde otro equipo'),
    ('H04', 'de-una-vez', 'un envío grande'),
    ('H04', 'de-a-poco', 'muchos envíos chicos'),
    ('H05', 'muchos-puertos', 'prueba muchos puertos de un equipo'),
    ('H05', 'muchos-equipos', 'prueba un puerto en muchos equipos'),
    ('H06', 'otro-programa', 'cambia la base sin pasar por el programa de préstamos'),
    ('H06', 'fuera-de-hora', 'usa el programa de préstamos con la biblioteca cerrada'),
    ('H07', 'de-una-vez', 'pide toda la tabla'),
    ('H07', 'de-a-poco', 'la pide por partes'),
    ('H08', 'otra-accion', 'hace algo que la tarea no pedía'),
    ('H08', 'otro-objeto', 'hace lo pedido sobre un archivo que no correspondía'),
    ('H09', 'en-un-archivo', 'la orden venía en un archivo'),
    ('H09', 'en-una-pagina', 'la orden venía en una página web'),
    ('H10', 'borrar', 'borra copias ya hechas'),
    ('H10', 'apagar', 'apaga la tarea que las hace');

-- version es la que corre hoy.
INSERT INTO reglas VALUES
    ('R1', 2, 'H01', 'cinco ingresos fallidos y uno correcto de la misma cuenta en diez minutos'),
    ('R2', 1, 'H02', 'uso de sudo o cambio de grupo en una cuenta que no administra'),
    ('R3', 1, 'H04', 'más de 500 MB hacia afuera en una hora'),
    ('R4', 1, 'H06', 'cambio en préstamos que no hizo el programa de préstamos'),
    ('R5', 1, 'H06', 'cambio en préstamos con la biblioteca cerrada'),
    ('R6', 1, 'H08', 'acción del agente que no figura en la tarea');

-- esperado y salio dicen «avisa» o «no avisa». Sin forma, es un caso parecido y permitido.
INSERT INTO pruebas VALUES
    ('P01', '2026-11-10', 'R1', 1, 'catalogo', 'intentos', 'avisa', 'avisa'),
    ('P02', '2026-11-10', 'R1', 1, 'puesto-2', 'intentos', 'avisa', 'avisa'),
    ('P03', '2026-11-24', 'R1', 2, 'catalogo', 'intentos', 'avisa', 'avisa'),
    ('P04', '2026-11-24', 'R1', 2, 'archivos', 'intentos', 'avisa', 'avisa'),
    ('P05', '2026-11-24', 'R1', 2, 'respaldo', 'intentos', 'avisa', 'avisa'),
    ('P06', '2026-11-24', 'R1', 2, 'puesto-1', 'intentos', 'avisa', 'avisa'),
    ('P07', '2026-11-24', 'R1', 2, 'movil-2', 'intentos', 'avisa', 'avisa'),
    ('P08', '2026-11-25', 'R1', 2, 'puesto-3', NULL, 'no avisa', 'no avisa'),
    ('P09', '2026-11-25', 'R1', 2, 'catalogo', 'a-la-primera', 'avisa', 'no avisa'),
    ('P10', '2026-11-26', 'R2', 1, 'catalogo', 'sudo', 'avisa', 'avisa'),
    ('P11', '2026-11-26', 'R2', 1, 'catalogo', 'grupo', 'avisa', 'avisa'),
    ('P12', '2026-11-26', 'R2', 1, 'archivos', 'sudo', 'avisa', 'avisa'),
    ('P13', '2026-11-26', 'R2', 1, 'puesto-1', 'sudo', 'avisa', 'avisa'),
    ('P14', '2026-11-26', 'R2', 1, 'puesto-2', 'sudo', 'avisa', 'avisa'),
    ('P15', '2026-11-26', 'R2', 1, 'movil-1', 'sudo', 'avisa', 'avisa'),
    ('P16', '2026-11-27', 'R2', 1, 'puesto-3', NULL, 'no avisa', 'avisa'),
    ('P17', '2026-11-30', 'R4', 1, 'catalogo', 'otro-programa', 'avisa', 'avisa'),
    ('P18', '2026-11-30', 'R5', 1, 'catalogo', 'fuera-de-hora', 'avisa', 'avisa'),
    ('P19', '2026-12-02', 'R6', 1, 'catalogo', 'otra-accion', 'avisa', 'avisa'),
    ('P20', '2026-12-02', 'R6', 1, 'puesto-1', 'otra-accion', 'avisa', 'avisa'),
    ('P21', '2026-12-02', 'R6', 1, 'puesto-2', 'otra-accion', 'avisa', 'no avisa'),
    ('P22', '2026-12-02', 'R6', 1, 'puesto-3', 'otra-accion', 'avisa', 'avisa');

-- Tres ensayos de H01 en catalogo, uno por forma, para correr R1.sql.
CREATE TABLE ensayo (forma TEXT, hora TEXT, actor TEXT, accion TEXT, objeto TEXT, resultado TEXT, repite TEXT);
INSERT INTO ensayo VALUES
    ('intentos', '2026-11-24T12:00:00Z', 'tomas', 'ingreso', NULL, 'fallo', NULL),
    ('intentos', '2026-11-24T12:01:00Z', 'tomas', 'ingreso', NULL, 'fallo', NULL),
    ('intentos', '2026-11-24T12:02:00Z', 'tomas', 'ingreso', NULL, 'fallo', NULL),
    ('intentos', '2026-11-24T12:03:00Z', 'tomas', 'ingreso', NULL, 'fallo', NULL),
    ('intentos', '2026-11-24T12:04:00Z', 'tomas', 'ingreso', NULL, 'fallo', NULL),
    ('intentos', '2026-11-24T12:05:00Z', 'tomas', 'ingreso', NULL, 'éxito', NULL),
    ('a-la-primera', '2026-11-25T02:10:00Z', 'rocio', 'ingreso', NULL, 'éxito', NULL),
    ('sesion-abierta', '2026-11-25T15:40:00Z', 'irene', 'leer', 'lectores', 'éxito', NULL);
