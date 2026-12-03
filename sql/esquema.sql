CREATE TABLE IF NOT EXISTS solicitudes (
    id INTEGER PRIMARY KEY,
    asunto TEXT NOT NULL CHECK (length(trim(asunto)) BETWEEN 5 AND 100),
    descripcion TEXT NOT NULL CHECK (length(trim(descripcion)) BETWEEN 10 AND 1000),
    categoria TEXT NOT NULL CHECK (categoria IN ('Soporte', 'Acceso', 'Otro')),
    prioridad TEXT NOT NULL CHECK (prioridad IN ('Baja', 'Media', 'Alta')),
    estado TEXT NOT NULL DEFAULT 'Abierta' CHECK (estado IN ('Abierta', 'En proceso', 'Cerrada')),
    fecha_creacion TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ', 'now'))
);
