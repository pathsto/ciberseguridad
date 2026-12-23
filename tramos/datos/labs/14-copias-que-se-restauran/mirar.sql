PRAGMA integrity_check;
SELECT 'plantas', COUNT(*) FROM plantas;
SELECT 'floraciones', COUNT(*) FROM floraciones;
SELECT 'ronda', ronda, COUNT(*) FROM plantas GROUP BY ronda;
