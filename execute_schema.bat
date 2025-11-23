@echo off
REM Script para ejecutar el schema de base de datos MySQL
REM Asegúrate de tener MySQL instalado y en el PATH

echo ========================================
echo Ejecutando Script de Base de Datos
echo ========================================
echo.

REM Solicitar contraseña
set /p password="Ingresa la contraseña de MySQL root: "

echo.
echo Ejecutando create_database_schema.sql...
echo.

REM Ejecutar el script SQL
mysql -u root -p%password% < create_database_schema.sql

if %ERRORLEVEL% EQU 0 (
    echo.
    echo ========================================
    echo ✓ Base de datos creada exitosamente
    echo ========================================
    echo.
    echo Las siguientes tablas han sido creadas:
    echo   1. users
    echo   2. device_types
    echo   3. devices
    echo   4. deliveries
    echo   5. receptions
    echo   6. maintenances
    echo   7. invoices
    echo   8. payments
    echo.
    echo Datos de ejemplo han sido insertados.
    echo.
) else (
    echo.
    echo ========================================
    echo ✗ Error al crear la base de datos
    echo ========================================
    echo.
    echo Verifica:
    echo   - MySQL está instalado y corriendo
    echo   - La contraseña es correcta
    echo   - Tienes permisos suficientes
    echo.
)

pause
