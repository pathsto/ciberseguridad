-- Borra la base y los cuatro roles de esta clase. Se corre como superusuario.
DROP DATABASE IF EXISTS mapoteca;
DROP ROLE IF EXISTS propietario, aplicacion, lectura, agente;
