-- La tabla de ocho filas de las lecturas 1 y 2.
CREATE TABLE mini (id INTEGER PRIMARY KEY, momento TEXT, molinete TEXT, pase TEXT, resultado TEXT);
INSERT INTO mini VALUES
  (1, '09:02', 'M03', 'P07', 'paso'),
  (2, '09:05', 'M01', 'P02', 'paso'),
  (3, '09:05', 'M03', 'P05', 'rechazado'),
  (4, '09:11', 'M02', 'P02', 'paso'),
  (5, '09:20', 'M01', 'P07', 'paso'),
  (6, '09:31', 'M03', 'P02', 'rechazado'),
  (7, '09:40', 'M02', 'P01', 'paso'),
  (8, '09:08', 'M12', 'P07', 'paso');
SELECT id, momento, molinete FROM mini WHERE pase = 'P07';
EXPLAIN QUERY PLAN SELECT id, momento, molinete FROM mini WHERE pase = 'P07';
EXPLAIN QUERY PLAN SELECT id, momento, molinete FROM mini WHERE id = 5;
CREATE INDEX mini_pase ON mini (pase);
EXPLAIN QUERY PLAN SELECT id, momento, molinete FROM mini WHERE pase = 'P07';
DROP INDEX mini_pase;
CREATE INDEX mini_pase_momento ON mini (pase, momento);
SELECT id, momento, molinete FROM mini WHERE pase = 'P07';
EXPLAIN QUERY PLAN SELECT id, molinete FROM mini WHERE pase = 'P07';
EXPLAIN QUERY PLAN SELECT id, molinete FROM mini WHERE pase = 'P07' AND momento >= '09:05';
EXPLAIN QUERY PLAN SELECT id, molinete FROM mini WHERE momento = '09:05';
