from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_login import LoginManager
from config import config
import os

# Initialize extensions
db = SQLAlchemy()
migrate = Migrate()
login_manager = LoginManager()


def create_app(config_name='default'):
    """
    Application factory pattern.
    Args: config_name: Configuration to use (development, production, testing)
    Returns: Flask application instance
    """
    # Get the absolute path to the app directory
    app_dir = os.path.dirname(os.path.abspath(__file__))
    
    # Specify template and static folders
    template_dir = os.path.join(app_dir, 'View')
    static_dir = os.path.join(app_dir, 'static')
    
    # Create Flask app with custom template and static folders
    app = Flask(__name__, 
                template_folder=template_dir,
                static_folder=static_dir)
    
    # Load configuration
    app.config.from_object(config[config_name])
    
    # Initialize extensions with app
    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)
    
    # Configure login manager
    login_manager.login_view = 'auth.login'
    login_manager.login_message = 'Please log in to access this page.'
    
    # Import models (important for migrations)
    with app.app_context():
        from app.Model import User, Asset, Threat, Vulnerability, Risk, Risk_Treatment
    
    # Register blueprints (controllers)
    from app.Controller.auth_controller import auth_bp
    from app.Controller.dashboard_controller import dashboard_bp
    from app.Controller.asset_controller import asset_bp
    from app.Controller.threat_controller import threat_bp
    from app.Controller.vulnerability_controller import vulnerability_bp
    from app.Controller.risk_controller import risk_bp
    from app.Controller.treatment_controller import treatment_bp
    from app.Controller.report_controller import report_bp
    
    app.register_blueprint(auth_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(asset_bp)
    app.register_blueprint(threat_bp)
    app.register_blueprint(vulnerability_bp)
    app.register_blueprint(risk_bp)
    app.register_blueprint(treatment_bp)
    app.register_blueprint(report_bp)
    
    return app


@login_manager.user_loader
def load_user(user_id):
    """Load user by ID for Flask-Login."""
    from app.Model.User import User
    return User.query.get(int(user_id))
