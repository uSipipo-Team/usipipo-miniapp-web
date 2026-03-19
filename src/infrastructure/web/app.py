"""Flask application factory."""

from flask import Flask
from flask import session


def create_app() -> Flask:
    """Create and configure the Flask application."""
    app = Flask(
        __name__,
        template_folder="templates",
        static_folder="static",
    )

    # Configuration
    app.config.from_mapping(
        SECRET_KEY="dev-secret-key-change-in-production",
        SESSION_COOKIE_NAME="usipipo_session",
    )

    # Register blueprints
    from src.features.auth.routes import auth_bp
    from src.features.dashboard.routes import dashboard_bp
    from src.features.keys.routes import keys_bp
    from src.features.payments.routes import payments_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(keys_bp)
    app.register_blueprint(payments_bp)

    @app.route("/")
    def index():
        """Root endpoint."""
        return "🚀 uSipipo Mini App - Running"

    @app.route("/health")
    def health():
        """Health check endpoint."""
        return {"status": "healthy"}

    return app
