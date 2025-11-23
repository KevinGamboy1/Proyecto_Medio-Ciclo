-- Actualizar tabla users para agregar columnas phone y department
USE flask_crud_db;

-- Agregar columna phone
ALTER TABLE users 
ADD COLUMN phone VARCHAR(20) AFTER role;

-- Agregar columna department
ALTER TABLE users 
ADD COLUMN department VARCHAR(100) AFTER phone;

-- Verificar la estructura actualizada
DESCRIBE users;
