-- Se puede ejecutar varias veces: solo crea lo que no existe.

CREATE TABLE IF NOT EXISTS aparcamiento (
    id        text PRIMARY KEY,
    -- Admite NULL porque algunos códigos no aparecen en el catálogo.
    nombre    text,
    direccion text,
    latitud   double precision,
    longitud  double precision
);

CREATE TABLE IF NOT EXISTS lectura (
    id_aparcamiento text REFERENCES aparcamiento(id),
    hora_captura    timestamptz,
    plazas_libres   integer NOT NULL CHECK (plazas_libres >= 0),
    PRIMARY KEY (id_aparcamiento, hora_captura)
);

CREATE TABLE IF NOT EXISTS ejecucion (
    id              bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    iniciada_en     timestamptz NOT NULL,
    lecturas_nuevas integer NOT NULL,
    error           text
);