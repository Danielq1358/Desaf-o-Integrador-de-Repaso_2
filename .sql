-- Tabla de Roles para normalizar tipo_usuario
CREATE TABLE IF NOT EXISTS roles (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(20) NOT NULL UNIQUE
);

-- Insertar roles por defecto
INSERT INTO roles (nombre) VALUES ('ADMIN'), ('USER');

-- Tabla de Usuarios
CREATE TABLE IF NOT EXISTS usuarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    usuario VARCHAR(50) NOT NULL UNIQUE,
    password VARCHAR(100) NOT NULL,
    tipo_usuario INT NOT NULL,
    fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    ultimo_acceso TIMESTAMP NULL ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (tipo_usuario) REFERENCES roles(id)
);

-- Datos iniciales para pruebas (poblar_datos.sql)
INSERT INTO usuarios (usuario, password, tipo_usuario) VALUES 
('Ignacio', 'admin123', 1), -- Administrador
('Alexel', 'user123', 2), -- Usuario común
('Fabricio', 'user456', 2);