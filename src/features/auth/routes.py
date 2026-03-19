"""Authentication routes for MiniApp."""

from flask import Blueprint, request, redirect, make_response, render_template

from src.infrastructure.api.client import BackendClient
from src.core.config import settings

auth_bp = Blueprint("auth", __name__, url_prefix="/auth")


@auth_bp.route("/login")
def login_page():
    """Página de login con Telegram."""
    return render_template("auth/login.html")


@auth_bp.route("/telegram", methods=["POST"])
def authenticate_telegram():
    """
    Autentica con Telegram initData.

    Recibe initData desde Telegram WebApp y obtiene JWT del backend.
    """
    init_data = request.form.get("init_data")

    if not init_data:
        return {"error": "Missing init_data"}, 400

    # Autenticar con backend
    backend = BackendClient(settings.BACKEND_URL, "")
    result = backend.auth.authenticate_telegram(init_data)

    if not result:
        return {"error": "Authentication failed"}, 401

    access_token = result["access_token"]

    # Redirigir a dashboard con JWT en cookie
    response = make_response(redirect("/dashboard"))
    response.set_cookie(
        key="jwt_token",
        value=access_token,
        httponly=True,
        secure=False,  # True en producción con HTTPS
        samesite="lax",
        max_age=86400,  # 24 horas
    )

    return response


@auth_bp.route("/logout")
def logout():
    """Cierra sesión."""
    response = make_response(redirect("/auth/login"))
    response.delete_cookie("jwt_token")
    return response
