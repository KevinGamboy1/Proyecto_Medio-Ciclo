"""
Script para crear un usuario de prueba con contraseña
Ejecutar: python create_test_user.py
"""
from app import create_app, db
from app.models import User

app = create_app()

with app.app_context():
    # Verificar si el usuario ya existe
    user = User.query.filter_by(email='juan@gmail.com').first()
    
    if user:
        # Actualizar contraseña si ya existe
        user.set_password('juan')
        print(f'[OK] Contrasena actualizada para: {user.email}')
    else:
        # Crear nuevo usuario
        user = User(
            name='Juan Perez',
            email='juan@gmail.com',
            role='administrador',
            phone='555-0101',
            department='IT'
        )
        user.set_password('juan')
        db.session.add(user)
        print(f'[OK] Usuario creado: {user.email}')
    
    db.session.commit()
    print(f'\nEmail: juan@gmail.com')
    print(f'Contrasena: juan')
    print(f'\nUsuario listo para usar!')

