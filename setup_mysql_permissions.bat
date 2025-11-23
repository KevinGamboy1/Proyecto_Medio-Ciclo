@echo off
echo ============================================
echo Configurando permisos de MySQL en Docker
echo ============================================
echo.
echo IMPORTANTE: Necesitas la contraseña de root de MySQL
echo.
set /p MYSQL_PASSWORD="root"

echo.
echo Ejecutando comandos SQL...
docker exec mysql_flask_app mysql -u root -p%MYSQL_PASSWORD% -e "GRANT ALL PRIVILEGES ON *.* TO 'root'@'%%' WITH GRANT OPTION; FLUSH PRIVILEGES; CREATE DATABASE IF NOT EXISTS flask_crud_db;"

if %ERRORLEVEL% EQU 0 (
    echo.
    echo ============================================
    echo ^✓ Permisos configurados correctamente!
    echo ============================================
    echo.
    echo Ahora actualiza tu archivo .env con:
    echo DATABASE_URL=mysql+pymysql://root:TU_PASSWORD@127.0.0.1/flask_crud_db
    echo.
    echo Y ejecuta: python run.py
) else (
    echo.
    echo ============================================
    echo ^✗ Error al configurar permisos
    echo ============================================
    echo Verifica que la contraseña sea correcta
)

pause
