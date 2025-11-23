# Sistema de Gestión de Dispositivos - Documentación de Base de Datos

## 📋 Resumen del Sistema

Este sistema gestiona **8 tablas** para el control completo de dispositivos, incluyendo:
- ✅ Gestión de usuarios y dispositivos
- ✅ Entregas y recepciones
- ✅ Mantenimiento
- ✅ Facturación y cobros

---

## 🗄️ Estructura de las 8 Tablas

### 1. **users** (Usuarios)
Almacena información de los usuarios del sistema.

**Campos principales:**
- `id`: Identificador único
- `name`: Nombre del usuario
- `email`: Correo electrónico (único)
- `role`: Rol (empleado, administrador, técnico)
- `phone`: Teléfono
- `department`: Departamento

---

### 2. **device_types** (Tipos de Dispositivos)
Categorías de dispositivos (Laptop, Desktop, Tablet, etc.)

**Campos principales:**
- `id`: Identificador único
- `name`: Nombre del tipo (único)
- `description`: Descripción del tipo

---

### 3. **devices** (Dispositivos)
Registro de todos los dispositivos del sistema.

**Campos principales:**
- `id`: Identificador único
- `serial_number`: Número de serie (único)
- `brand`: Marca
- `model`: Modelo
- `device_type_id`: Tipo de dispositivo (FK)
- `user_id`: Usuario asignado (FK)
- `status`: Estado (disponible, asignado, en_mantenimiento, dado_de_baja)
- `purchase_date`: Fecha de compra
- `warranty_expiration`: Vencimiento de garantía

---

### 4. **deliveries** (Entregas)
Registro de entregas de dispositivos a usuarios.

**Campos principales:**
- `id`: Identificador único
- `device_id`: Dispositivo entregado (FK)
- `user_id`: Usuario que recibe (FK)
- `delivered_by`: Usuario que entrega (FK)
- `delivery_date`: Fecha de entrega
- `condition_notes`: Notas sobre el estado
- `signature`: Firma digital (ruta)

---

### 5. **receptions** (Recepciones/Devoluciones)
Registro de devoluciones de dispositivos.

**Campos principales:**
- `id`: Identificador único
- `device_id`: Dispositivo devuelto (FK)
- `user_id`: Usuario que devuelve (FK)
- `received_by`: Usuario que recibe (FK)
- `reception_date`: Fecha de recepción
- `damage_reported`: ¿Se reportó daño?
- `damage_description`: Descripción del daño
- `signature`: Firma digital (ruta)

---

### 6. **maintenances** (Mantenimientos)
Registro de mantenimientos preventivos y correctivos.

**Campos principales:**
- `id`: Identificador único
- `device_id`: Dispositivo (FK)
- `maintenance_type`: Tipo (preventivo, correctivo, garantía)
- `description`: Descripción del mantenimiento
- `technician_name`: Nombre del técnico
- `start_date`: Fecha de inicio
- `end_date`: Fecha de finalización
- `status`: Estado (en_proceso, completado, cancelado)
- `cost`: Costo del mantenimiento
- `parts_replaced`: Partes reemplazadas

---

### 7. **invoices** (Facturas)
Registro de facturas por mantenimientos u otros servicios.

**Campos principales:**
- `id`: Identificador único
- `invoice_number`: Número de factura (único)
- `user_id`: Usuario facturado (FK)
- `maintenance_id`: Mantenimiento relacionado (FK, opcional)
- `invoice_date`: Fecha de factura
- `due_date`: Fecha de vencimiento
- `subtotal`: Subtotal
- `tax`: Impuestos
- `total`: Total
- `status`: Estado (pendiente, pagada, vencida, cancelada)

---

### 8. **payments** (Pagos)
Registro de pagos realizados contra facturas.

**Campos principales:**
- `id`: Identificador único
- `invoice_id`: Factura pagada (FK)
- `payment_date`: Fecha de pago
- `amount`: Monto pagado
- `payment_method`: Método (efectivo, tarjeta, transferencia, cheque)
- `transaction_reference`: Referencia bancaria
- `notes`: Notas adicionales

---

## 🔗 Relaciones entre Tablas

```
users (1) ----< (N) devices
device_types (1) ----< (N) devices
devices (1) ----< (N) deliveries
devices (1) ----< (N) receptions
devices (1) ----< (N) maintenances
users (1) ----< (N) invoices
maintenances (1) ----< (N) invoices
invoices (1) ----< (N) payments
```

---

## 🚀 Cómo Ejecutar el Script SQL

### Opción 1: Desde MySQL Workbench
1. Abre MySQL Workbench
2. Conecta a tu servidor MySQL
3. Abre el archivo `create_database_schema.sql`
4. Ejecuta el script completo (⚡ icono de rayo o Ctrl+Shift+Enter)

### Opción 2: Desde línea de comandos
```bash
mysql -u root -p < create_database_schema.sql
```

### Opción 3: Desde PowerShell (Windows)
```powershell
Get-Content create_database_schema.sql | mysql -u root -p
```

---

## 📦 Archivos de Modelos Creados

Los siguientes archivos de modelos SQLAlchemy han sido creados en `app/models/`:

1. `user.py` - Modelo de usuarios
2. `device_type.py` - Modelo de tipos de dispositivos
3. `device.py` - Modelo de dispositivos
4. `delivery.py` - Modelo de entregas
5. `reception.py` - Modelo de recepciones
6. `maintenance.py` - Modelo de mantenimientos
7. `invoice.py` - Modelo de facturas
8. `payment.py` - Modelo de pagos
9. `__init__.py` - Exporta todos los modelos

---

## 🔄 Próximos Pasos

1. **Ejecutar el script SQL** para crear las tablas en MySQL
2. **Crear migraciones** con Flask-Migrate (opcional pero recomendado)
3. **Crear rutas/controladores** para cada modelo
4. **Crear servicios** de lógica de negocio
5. **Crear templates** para las vistas

---

## 💡 Datos de Ejemplo

El script SQL incluye datos de ejemplo:
- 6 tipos de dispositivos
- 4 usuarios
- 5 dispositivos

Estos datos te ayudarán a probar el sistema inmediatamente.
