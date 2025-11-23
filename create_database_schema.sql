-- ============================================
-- Script de Creación de Base de Datos
-- Sistema de Gestión de Dispositivos
-- 8 Tablas: users, device_types, devices, deliveries, 
--           receptions, maintenances, invoices, payments
-- ============================================

-- Crear la base de datos si no existe
CREATE DATABASE IF NOT EXISTS flask_crud_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

USE flask_crud_db;

-- ============================================
-- Tabla 1: users (Usuarios del sistema)
-- ============================================
CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(64) NOT NULL,
    email VARCHAR(120) NOT NULL UNIQUE,
    role VARCHAR(20),
    phone VARCHAR(20),
    department VARCHAR(100),
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_name (name),
    INDEX idx_email (email)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ============================================
-- Tabla 2: device_types (Tipos de dispositivos)
-- ============================================
CREATE TABLE IF NOT EXISTS device_types (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL UNIQUE,
    description TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ============================================
-- Tabla 3: devices (Dispositivos)
-- ============================================
CREATE TABLE IF NOT EXISTS devices (
    id INT AUTO_INCREMENT PRIMARY KEY,
    serial_number VARCHAR(100) NOT NULL UNIQUE,
    brand VARCHAR(100),
    model VARCHAR(100),
    device_type_id INT NOT NULL,
    user_id INT,
    status VARCHAR(50) DEFAULT 'disponible',
    purchase_date DATE,
    warranty_expiration DATE,
    notes TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_serial_number (serial_number),
    INDEX idx_status (status),
    FOREIGN KEY (device_type_id) REFERENCES device_types(id) ON DELETE RESTRICT,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE SET NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ============================================
-- Tabla 4: deliveries (Entregas de dispositivos)
-- ============================================
CREATE TABLE IF NOT EXISTS deliveries (
    id INT AUTO_INCREMENT PRIMARY KEY,
    device_id INT NOT NULL,
    user_id INT NOT NULL,
    delivered_by INT NOT NULL,
    delivery_date DATETIME DEFAULT CURRENT_TIMESTAMP,
    condition_notes TEXT,
    signature VARCHAR(255),
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_delivery_date (delivery_date),
    FOREIGN KEY (device_id) REFERENCES devices(id) ON DELETE CASCADE,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (delivered_by) REFERENCES users(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ============================================
-- Tabla 5: receptions (Recepciones/Devoluciones de dispositivos)
-- ============================================
CREATE TABLE IF NOT EXISTS receptions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    device_id INT NOT NULL,
    user_id INT NOT NULL,
    received_by INT NOT NULL,
    reception_date DATETIME DEFAULT CURRENT_TIMESTAMP,
    condition_notes TEXT,
    damage_reported BOOLEAN DEFAULT FALSE,
    damage_description TEXT,
    signature VARCHAR(255),
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_reception_date (reception_date),
    FOREIGN KEY (device_id) REFERENCES devices(id) ON DELETE CASCADE,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (received_by) REFERENCES users(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ============================================
-- Tabla 6: maintenances (Mantenimientos)
-- ============================================
CREATE TABLE IF NOT EXISTS maintenances (
    id INT AUTO_INCREMENT PRIMARY KEY,
    device_id INT NOT NULL,
    maintenance_type VARCHAR(50) NOT NULL,
    description TEXT NOT NULL,
    technician_name VARCHAR(100),
    start_date DATETIME DEFAULT CURRENT_TIMESTAMP,
    end_date DATETIME,
    status VARCHAR(50) DEFAULT 'en_proceso',
    cost DECIMAL(10, 2) DEFAULT 0.00,
    parts_replaced TEXT,
    notes TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_status (status),
    INDEX idx_maintenance_type (maintenance_type),
    FOREIGN KEY (device_id) REFERENCES devices(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ============================================
-- Tabla 7: invoices (Facturas)
-- ============================================
CREATE TABLE IF NOT EXISTS invoices (
    id INT AUTO_INCREMENT PRIMARY KEY,
    invoice_number VARCHAR(50) NOT NULL UNIQUE,
    user_id INT NOT NULL,
    maintenance_id INT,
    invoice_date DATETIME DEFAULT CURRENT_TIMESTAMP,
    due_date DATETIME,
    subtotal DECIMAL(10, 2) NOT NULL,
    tax DECIMAL(10, 2) DEFAULT 0.00,
    total DECIMAL(10, 2) NOT NULL,
    status VARCHAR(50) DEFAULT 'pendiente',
    description TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_invoice_number (invoice_number),
    INDEX idx_status (status),
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (maintenance_id) REFERENCES maintenances(id) ON DELETE SET NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ============================================
-- Tabla 8: payments (Pagos)
-- ============================================
CREATE TABLE IF NOT EXISTS payments (
    id INT AUTO_INCREMENT PRIMARY KEY,
    invoice_id INT NOT NULL,
    payment_date DATETIME DEFAULT CURRENT_TIMESTAMP,
    amount DECIMAL(10, 2) NOT NULL,
    payment_method VARCHAR(50),
    transaction_reference VARCHAR(100),
    notes TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_payment_date (payment_date),
    FOREIGN KEY (invoice_id) REFERENCES invoices(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ============================================
-- Datos de ejemplo (Opcional)
-- ============================================

-- Insertar tipos de dispositivos
INSERT INTO device_types (name, description) VALUES
('Laptop', 'Computadoras portátiles'),
('Desktop', 'Computadoras de escritorio'),
('Tablet', 'Tabletas'),
('Smartphone', 'Teléfonos inteligentes'),
('Monitor', 'Monitores y pantallas'),
('Impresora', 'Impresoras y multifuncionales');

-- Insertar usuarios de ejemplo
INSERT INTO users (name, email, role, phone, department) VALUES
('Juan Pérez', 'juan.perez@empresa.com', 'empleado', '555-0101', 'IT'),
('María García', 'maria.garcia@empresa.com', 'administrador', '555-0102', 'Administración'),
('Carlos López', 'carlos.lopez@empresa.com', 'empleado', '555-0103', 'Ventas'),
('Ana Martínez', 'ana.martinez@empresa.com', 'tecnico', '555-0104', 'Soporte Técnico');

-- Insertar dispositivos de ejemplo
INSERT INTO devices (serial_number, brand, model, device_type_id, status, purchase_date, warranty_expiration) VALUES
('LAP001', 'Dell', 'Latitude 5420', 1, 'disponible', '2024-01-15', '2027-01-15'),
('LAP002', 'HP', 'EliteBook 840', 1, 'disponible', '2024-02-20', '2027-02-20'),
('DSK001', 'Lenovo', 'ThinkCentre M720', 2, 'disponible', '2024-03-10', '2027-03-10'),
('TAB001', 'Samsung', 'Galaxy Tab S8', 3, 'disponible', '2024-04-05', '2026-04-05'),
('PHN001', 'Apple', 'iPhone 14', 4, 'disponible', '2024-05-12', '2025-05-12');

-- ============================================
-- Verificación de tablas creadas
-- ============================================
SHOW TABLES;

-- Mostrar estructura de cada tabla
DESCRIBE users;
DESCRIBE device_types;
DESCRIBE devices;
DESCRIBE deliveries;
DESCRIBE receptions;
DESCRIBE maintenances;
DESCRIBE invoices;
DESCRIBE payments;
