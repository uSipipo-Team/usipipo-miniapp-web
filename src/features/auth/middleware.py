"""Middleware de autenticación."""

from functools import wraps
from flask import request, redirect, url_for, session

from src.infrastructure.api.client import BackendClient
from src.core.config import settings


def require_auth(f):
    """Decorator para requerir autenticación en routes."""

    @wraps(f)
    def decorated_function(*args, **kwargs):
        # Obtuir token de cookie
        jwt_token = request.cookies.get("jwt_token")

        if not jwt_token:
            return redirect(url_for("auth.login_page"))

        # Verificar token con backend
        backend = BackendClient(settings.BACKEND_URL, jwt_token)
        user = backend.users.get_me()

        if not user:
            # Token inválido
            response = redirect(url_for("auth.login_page"))
            response.delete_cookie("jwt_token")
            return response

        # Agregar usuario y backend al contexto
        request.state.user = user
        request.state.backend = backend

        return f(*args, **kwargs)

    return decorated_function
