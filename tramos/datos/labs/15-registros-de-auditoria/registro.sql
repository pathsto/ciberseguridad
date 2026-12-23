-- El registro de cambios. Lo crea duena.
BEGIN;

-- 1. Dónde se anota.
CREATE TABLE cambios (
    id              bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    cuando          timestamptz(0) NOT NULL DEFAULT now(),
    rol             text    NOT NULL,
    operacion       text    NOT NULL,
    arbol           integer NOT NULL,
    nombre_antes    text,
    nombre_despues  text,
    riego_antes     integer,
    riego_despues   integer,
    telefono_cambio boolean NOT NULL
);

-- 2. Qué se anota.
CREATE FUNCTION anotar_cambio() RETURNS trigger
LANGUAGE plpgsql
SECURITY DEFINER
SET search_path = pg_catalog, pg_temp
AS $$
BEGIN
    IF TG_OP = 'INSERT' THEN
        INSERT INTO public.cambios (rol, operacion, arbol,
            nombre_antes, nombre_despues, riego_antes, riego_despues, telefono_cambio)
        VALUES (session_user, TG_OP, NEW.id,
            NULL, NEW.nombre, NULL, NEW.riego, NEW.telefono IS NOT NULL);
    ELSIF TG_OP = 'UPDATE' THEN
        INSERT INTO public.cambios (rol, operacion, arbol,
            nombre_antes, nombre_despues, riego_antes, riego_despues, telefono_cambio)
        VALUES (session_user, TG_OP, OLD.id,
            OLD.nombre, NEW.nombre, OLD.riego, NEW.riego,
            OLD.telefono IS DISTINCT FROM NEW.telefono);
    ELSIF TG_OP = 'DELETE' THEN
        INSERT INTO public.cambios (rol, operacion, arbol,
            nombre_antes, nombre_despues, riego_antes, riego_despues, telefono_cambio)
        VALUES (session_user, TG_OP, OLD.id,
            OLD.nombre, NULL, OLD.riego, NULL, OLD.telefono IS NOT NULL);
    END IF;
    RETURN NULL;  -- en un trigger AFTER, este valor no se usa
END;
$$;

-- 3. Nadie más puede colgar esta función de otra tabla.
REVOKE ALL ON FUNCTION anotar_cambio() FROM PUBLIC;

-- 4. Cuándo se anota.
CREATE TRIGGER anotar_cambio
AFTER INSERT OR UPDATE OR DELETE ON arboles
FOR EACH ROW EXECUTE FUNCTION anotar_cambio();

COMMIT;
