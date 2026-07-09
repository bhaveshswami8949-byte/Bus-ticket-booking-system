from flask import Flask
from user import user_bp
from admin import admin_bp

def create_app():
    app = Flask(__name__)
    app.secret_key = "super_secret_key" # Required for form security

    # Register the separated modules
    app.register_blueprint(user_bp)
    app.register_blueprint(admin_bp)

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)