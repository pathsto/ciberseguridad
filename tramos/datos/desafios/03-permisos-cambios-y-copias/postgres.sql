-- Aeroclub ficticio, con datos inventados. Es optativo: el desafío se resuelve sin esto.
-- Arma en tu PostgreSQL la base de la parte 1, con los permisos tal como los recibís.
--
-- Solo en una máquina virtual tuya:
--   createdb:  sudo -u postgres createdb -T template0 aeroclub
--   armar:     sudo -u postgres psql -X -v ON_ERROR_STOP=1 -1 -d aeroclub < postgres.sql
--   probar:    sudo -u postgres psql -X -d aeroclub
--              y adentro: BEGIN; SET ROLE asistente; <tu instrucción>; \echo :SQLSTATE
--              ROLLBACK;  RESET ROLE;
--   borrar:    sudo -u postgres dropdb aeroclub
--              sudo -u postgres psql -X -c "DROP ROLE jefatura, torre, pizarra, asistente"
-- Si dice que un rol ya existe, no lo borres: ya lo usabas para otra cosa. Seguí sin esta base.
--
-- Fictional gliding club, with made-up data. Optional: the challenge can be solved without it.
-- Only in a virtual machine of your own. The commands above, in order: create the database, build it,
-- test (put your statement where it says <tu instrucción>) and delete everything.
-- If it says a role already exists, do not delete it: you were using it for something else. Go on without this.

CREATE ROLE jefatura;
CREATE ROLE torre LOGIN;
CREATE ROLE pizarra LOGIN;
CREATE ROLE asistente LOGIN;
GRANT USAGE, CREATE ON SCHEMA public TO jefatura;
SET ROLE jefatura;

CREATE TABLE planeadores (
    matricula text PRIMARY KEY,
    tipo      text NOT NULL,
    revision  date
);
CREATE TABLE pilotos (
    numero  integer PRIMARY KEY,
    nombre  text NOT NULL,
    celular text NOT NULL
);
CREATE TABLE reservas (
    id        integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    dia       date NOT NULL,
    planeador text NOT NULL REFERENCES planeadores (matricula),
    piloto    integer NOT NULL REFERENCES pilotos (numero),
    estado    text NOT NULL DEFAULT 'pedida' CHECK (estado IN ('pedida', 'confirmada'))
);
CREATE VIEW pilotos_publicos AS SELECT numero, nombre FROM pilotos;
CREATE TABLE cambios (
    id             bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    cuando         timestamptz(0) NOT NULL DEFAULT now(),
    rol            text NOT NULL,
    operacion      text NOT NULL,
    planeador      text NOT NULL,
    revision_antes date,
    revision_despues date
);

CREATE FUNCTION anotar_revision() RETURNS trigger
LANGUAGE plpgsql SECURITY DEFINER SET search_path = pg_catalog, pg_temp
AS $$
BEGIN
    IF TG_OP = 'INSERT' THEN
        INSERT INTO public.cambios (rol, operacion, planeador, revision_antes, revision_despues)
        VALUES (session_user, TG_OP, NEW.matricula, NULL, NEW.revision);
    ELSIF TG_OP = 'UPDATE' THEN
        INSERT INTO public.cambios (rol, operacion, planeador, revision_antes, revision_despues)
        VALUES (session_user, TG_OP, OLD.matricula, OLD.revision, NEW.revision);
    ELSE
        INSERT INTO public.cambios (rol, operacion, planeador, revision_antes, revision_despues)
        VALUES (session_user, TG_OP, OLD.matricula, OLD.revision, NULL);
    END IF;
    RETURN NULL;
END;
$$;
REVOKE ALL ON FUNCTION anotar_revision() FROM PUBLIC;

INSERT INTO planeadores VALUES
    ('PL-1', 'escuela', '2028-09-01'), ('PL-2', 'escuela', '2028-04-14'),
    ('PL-3', 'biplaza', '2028-09-01'), ('PL-4', 'biplaza', '2028-09-01'),
    ('PL-5', 'monoplaza', '2028-09-01'), ('PL-6', 'monoplaza', '2028-09-01'),
    ('PL-7', 'escuela', '2028-03-10');
INSERT INTO pilotos VALUES (1, 'Abel', '555-0401'), (2, 'Norma', '555-0402'), (3, 'Iris', '555-0403');
INSERT INTO reservas (dia, planeador, piloto, estado) VALUES
    ('2027-10-16', 'PL-3', 1, 'confirmada'), ('2027-10-17', 'PL-2', 2, 'pedida');

CREATE TRIGGER anotar_revision
AFTER INSERT OR UPDATE OR DELETE ON planeadores
FOR EACH ROW EXECUTE FUNCTION anotar_revision();

GRANT SELECT, INSERT, UPDATE ON planeadores, pilotos TO torre;
GRANT SELECT, INSERT ON reservas, cambios TO torre;
GRANT SELECT ON pilotos_publicos TO torre;
GRANT SELECT ON planeadores, reservas TO pizarra, asistente;
GRANT SELECT, UPDATE ON pilotos_publicos TO pizarra;
GRANT SELECT ON pilotos_publicos TO asistente;
GRANT UPDATE (revision) ON planeadores TO asistente;
GRANT INSERT (dia, planeador, piloto, estado) ON reservas TO asistente;
RESET ROLE;
