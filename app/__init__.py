from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_login import LoginManager
from config import Config

db = SQLAlchemy()
migrate = Migrate()
login_manager = LoginManager()

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)
    
    # Configure login
    login_manager.login_view = 'auth.login'
    login_manager.login_message = 'Por favor inicia sesión para acceder a esta página.'
    login_manager.login_message_category = 'warning'
    
    @login_manager.user_loader
    def load_user(user_id):
        from app.models import User
        return User.query.get(int(user_id))

    # Register blueprints
    from app.routes.auth_routes import bp as auth_bp
    app.register_blueprint(auth_bp)
    
    from app.routes.dashboard_routes import bp as dashboard_bp
    app.register_blueprint(dashboard_bp)
    
    from app.routes.user_routes import bp as user_bp
    app.register_blueprint(user_bp)
    
    from app.routes.device_type_routes import bp as device_type_bp
    app.register_blueprint(device_type_bp)
    
    from app.routes.device_routes import bp as device_bp
    app.register_blueprint(device_bp)
    
    from app.routes.delivery_routes import bp as delivery_bp
    app.register_blueprint(delivery_bp)
    
    from app.routes.reception_routes import bp as reception_bp
    app.register_blueprint(reception_bp)
    
    from app.routes.maintenance_routes import bp as maintenance_bp
    app.register_blueprint(maintenance_bp)
    
    from app.routes.invoice_routes import bp as invoice_bp
    app.register_blueprint(invoice_bp)
    
    from app.routes.payment_routes import bp as payment_bp
    app.register_blueprint(payment_bp)

    return app

