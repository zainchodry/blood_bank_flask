from flask import Flask
from config import Config
from app.extenshions import db, login_manager, migrate
from app.models import User
import os
from flask_login import current_user
from flask_wtf import CSRFProtect

csrf = CSRFProtect()


def create_app():
    app = Flask(__name__, template_folder=os.path.abspath('templates'))
    app.config.from_object(Config)

    db.init_app(app)
    login_manager.init_app(app)
    migrate.init_app(app, db)
    csrf.init_app(app)
    login_manager.login_view = "auth.login"

    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))
    
    @app.context_processor
    def inject_user():
        return dict(current_user=current_user)

    from app.routes.auth import auth
    from app.routes.admin_routes import admin_bp
    from app.routes.donor_routes import donor_bp
    from app.routes.doctor_routes import doctor_bp
    from app.routes.requester_routes import requester_bp
    from app.routes.staff_routes import staff_bp

    app.register_blueprint(auth)
    app.register_blueprint(admin_bp)
    app.register_blueprint(donor_bp)
    app.register_blueprint(doctor_bp)
    app.register_blueprint(requester_bp)
    app.register_blueprint(staff_bp)
    
    with app.app_context():
        db.create_all()

    return app

