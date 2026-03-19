"""Dashboard routes."""

from flask import Blueprint, request, render_template, redirect, url_for

from src.infrastructure.api.client import BackendClient
from src.features.auth.middleware import require_auth

dashboard_bp = Blueprint("dashboard", __name__, url_prefix="/dashboard")


@dashboard_bp.route("/")
@require_auth
def dashboard():
    """Dashboard principal de la MiniApp."""
    user = request.state.user
    backend = request.state.backend

    # Obtener consumo
    usage = backend.billing.get_usage()

    # Obtener claves
    keys = backend.vpn.list_keys()

    return render_template(
        "dashboard/index.html",
        user=user,
        usage=usage,
        keys=keys,
    )
