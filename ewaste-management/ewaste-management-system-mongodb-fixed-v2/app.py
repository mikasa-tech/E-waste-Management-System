from flask import Flask, render_template, session
from config import Config
from database import init_db
from utils.email_sender import init_mail
from routes.auth import auth_bp
from routes.user import user_bp
from routes.admin import admin_bp
from models.user import User

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    
    # Initialize MongoDB
    init_db(app)
    
    # Initialize mail
    init_mail(app)
    
    # Context processor to provide current_user to all templates
    @app.context_processor
    def inject_user():
        current_user = None
        if 'user_id' in session:
            current_user = User.find_by_id(session['user_id'])
        return dict(current_user=current_user)
    
    # Register blueprints
    app.register_blueprint(auth_bp, url_prefix='/auth')
    app.register_blueprint(user_bp, url_prefix='/user')
    app.register_blueprint(admin_bp)
    
    # Main routes
    @app.route('/')
    def index():
        return render_template('index.html')
    
    @app.errorhandler(404)
    def not_found(error):
        return render_template('404.html'), 404
    
    @app.errorhandler(500)
    def internal_error(error):
        return render_template('500.html'), 500
    
    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, host='0.0.0.0', port=5000)
