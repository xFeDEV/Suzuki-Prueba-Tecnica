-- Filas ficticias que representan solicitudes ya registradas y su estado actual.
INSERT INTO solicitudes (id, asunto, descripcion, categoria, prioridad, estado, fecha_creacion)
VALUES
    (1, 'Impresora de recepción', 'La impresora de recepción no toma las hojas al imprimir.',
     'Soporte', 'Alta', 'Abierta', '2026-01-12T14:00:00.000Z'),
    (2, 'Acceso a inventario', 'Se solicita acceso a la aplicación interna de inventario.',
     'Acceso', 'Media', 'En proceso', '2026-01-11T14:00:00.000Z'),
    (3, 'Consulta de horario', 'Se confirmó el horario de atención del equipo administrativo.',
     'Otro', 'Baja', 'Cerrada', '2026-01-10T14:00:00.000Z')
ON CONFLICT(id) DO NOTHING;
