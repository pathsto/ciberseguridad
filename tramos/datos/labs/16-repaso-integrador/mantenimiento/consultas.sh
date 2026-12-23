#!/usr/bin/env bash
# Para quien mantiene la clase: las consultas de la solución, sobre la base recién armada. No lo abras antes de resolver.
set -euo pipefail
ver() {
    echo "\$ python3 sombreros.py correr trabajo/sombrereria.db \"$1\""
    python3 sombreros.py correr trabajo/sombrereria.db "$1"
    echo
}
echo '$ python3 sombreros.py usar'
python3 sombreros.py usar
echo
for tabla in fieltros clientes encargos salidas; do ver "SELECT * FROM $tabla"; done
ver "SELECT talon, COUNT(*) FROM encargos GROUP BY talon HAVING COUNT(*) > 1"
ver "SELECT * FROM encargos WHERE talon IN (SELECT talon FROM encargos WHERE talon IS NOT NULL GROUP BY talon HAVING COUNT(*) > 1)"
ver "SELECT e.id, e.fieltro, e.piezas, e.estado, s.piezas AS salieron FROM encargos AS e LEFT JOIN salidas AS s ON s.encargo = e.id ORDER BY e.id"
ver "SELECT e.id, e.fieltro, e.piezas FROM encargos AS e LEFT JOIN salidas AS s ON s.encargo = e.id WHERE e.estado = 'armado' AND s.encargo IS NULL"
ver "SELECT e.id FROM encargos AS e JOIN salidas AS s ON s.encargo = e.id WHERE e.estado = 'pendiente'"
ver "SELECT f.codigo, f.compradas, f.quedan, SUM(s.piezas) AS salieron, f.compradas - SUM(s.piezas) AS tendrian_que_quedar FROM fieltros AS f LEFT JOIN encargos AS e ON e.fieltro = f.codigo LEFT JOIN salidas AS s ON s.encargo = e.id GROUP BY f.codigo, f.compradas, f.quedan ORDER BY f.codigo"
