-- La comparación de la lectura 3, con un índice sobre una columna que casi siempre dice lo mismo.
SELECT count(*), min(molinete) FROM pasadas NOT INDEXED WHERE resultado = 'paso';
SELECT count(*), min(molinete) FROM pasadas WHERE resultado = 'paso';
SELECT count(*), min(molinete) FROM pasadas NOT INDEXED WHERE resultado = 'rechazado';
SELECT count(*), min(molinete) FROM pasadas WHERE resultado = 'rechazado';
