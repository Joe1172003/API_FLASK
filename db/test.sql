CREATE DATABASE IF NOT EXISTS crud_user
  DEFAULT CHARACTER SET utf8mb4
  DEFAULT COLLATE utf8mb4_0900_ai_ci;

USE crud_user;

-- Tabla de persona
CREATE TABLE IF NOT EXISTS persona (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    apellido VARCHAR(100) NOT NULL,
    email VARCHAR(150) NOT NULL UNIQUE,
    edad INT NOT NULL,
    telefono VARCHAR(20),
    direccion VARCHAR(255),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

-- Datos de prueba
INSERT INTO persona (nombre, apellido, email, edad, telefono, direccion) VALUES
('Sergio', 'Rodas', 'sergio@gmail.com', 23, '5555-1234', 'Guatemala'),
('Maria', 'Lopez', 'maria@gmail.com', 28, '5555-5678', 'Ciudad de Mexico'),
('Carlos', 'Martinez', 'carlos@gmail.com', 30, '5555-9012', 'San Salvador');
