-- Crear un nuevo usuario con permisos desde cualquier host
CREATE USER IF NOT EXISTS 'flaskuser'@'%' IDENTIFIED BY 'flask_password_123';

-- Dar todos los permisos en la base de datos flask_crud_db
GRANT ALL PRIVILEGES ON flask_crud_db.* TO 'flaskuser'@'%';

-- Crear la base de datos si no existe
CREATE DATABASE IF NOT EXISTS flask_crud_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

-- Aplicar los cambios
FLUSH PRIVILEGES;

-- Mostrar los usuarios creados
SELECT user, host FROM mysql.user WHERE user IN ('root', 'flaskuser');
