CREATE TABLE IF NOT EXISTS equipos (
    id SERIAL PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    tipo VARCHAR(50) NOT NULL,
    estado VARCHAR(30) NOT NULL
);

INSERT INTO equipos (nombre, tipo, estado) VALUES
('Servidor Debian 13', 'Servidor', 'Operativo'),
('Router Cisco', 'Redes', 'Operativo'),
('Switch Cisco', 'Redes', 'Operativo'),
('Portatil MSI', 'Ordenador', 'Operativo'),
('Firewall Linux', 'Seguridad', 'Mantenimiento');
