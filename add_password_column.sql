-- Agregar columna password_hash a la tabla users
USE flask_crud_db;

-- Agregar columna para contraseñas
ALTER TABLE users 
ADD COLUMN password_hash VARCHAR(255) AFTER email;

-- Crear usuario de prueba: juan@gmail.com / juan
-- Hash generado con Werkzeug para la contraseña 


--"juan"

INSERT INTO users (name, email, password_hash, role, phone, department) 
VALUES (
    'Juan Pérez',
    'juan@gmail.com',
    'scrypt:32768:8:1$lZxPvMGKuGDz6Qjr$c8f0e8c0e8c0e8c0e8c0e8c0e8c0e8c0e8c0e8c0e8c0e8c0e8c0e8c0e8c0e8c0e8c0e8c0e8c0e8c0e8c0e8c0',
    'administrador',
    '555-0101',
    'IT'
)
ON DUPLICATE KEY UPDATE 
    password_hash = VALUES(password_hash);

-- Nota: La contraseña real se debe establecer desde la aplicación
-- Este es solo un placeholder. Usa el formulario de registro o ejecuta:
-- python -c "from werkzeug.security import generate_password_hash; print(generate_password_hash('juan'))"

SELECT 'Columna password_hash agregada exitosamente' AS mensaje;
