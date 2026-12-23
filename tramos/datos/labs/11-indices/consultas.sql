-- Las cinco consultas de la práctica, una por línea. A y B buscan un pase; C, un rato del día.
SELECT id, momento, molinete, resultado FROM pasadas WHERE pase = 'P15582';
SELECT id, momento, molinete, resultado FROM pasadas WHERE pase = 'P15582' AND momento BETWEEN '2026-07-01 00:00:00' AND '2026-07-31 23:59:59';
SELECT id, momento, pase, molinete FROM pasadas WHERE momento BETWEEN '2026-07-14 10:00:00' AND '2026-07-14 10:02:59';
SELECT id, momento, pase, resultado FROM pasadas WHERE id = 150000;
SELECT count(*) FROM pasadas WHERE molinete = 'M07' AND resultado = 'rechazado';
