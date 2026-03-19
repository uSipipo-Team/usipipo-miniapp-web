"""Keys routes."""

from flask import Blueprint, request, render_template, redirect, url_for, flash
from uuid import UUID

from src.infrastructure.api.client import BackendClient
from src.features.auth.middleware import require_auth

keys_bp = Blueprint("keys", __name__, url_prefix="/keys")


@keys_bp.route("/new")
@require_auth
def new_key_page():
    """Página para crear nueva clave."""
    return render_template("keys/new.html")


@keys_bp.route("/", methods=["POST"])
@require_auth
def create_key():
    """Crea nueva clave VPN."""
    backend = request.state.backend

    name = request.form.get("name")
    vpn_type = request.form.get("vpn_type", "wireguard")
    data_limit_gb = float(request.form.get("data_limit_gb", 5.0))

    key = backend.vpn.create_key(
        name=name,
        vpn_type=vpn_type,
        data_limit_gb=data_limit_gb,
    )

    if not key:
        flash("Failed to create key", "error")
        return redirect(url_for("keys.new_key_page"))

    flash("Key created successfully", "success")
    return redirect(url_for("dashboard.dashboard"))


@keys_bp.route("/<key_id>")
@require_auth
def key_detail(key_id: str):
    """Detalles de una clave."""
    backend = request.state.backend

    key = backend.vpn.get_key(UUID(key_id))
    config = backend.vpn.get_key_config(UUID(key_id))

    if not key:
        flash("Key not found", "error")
        return redirect(url_for("dashboard.dashboard"))

    return render_template("keys/detail.html", key=key, config=config)


@keys_bp.route("/<key_id>", methods=["DELETE"])
@require_auth
def delete_key(key_id: str):
    """Elimina una clave."""
    backend = request.state.backend

    success = backend.vpn.delete_key(UUID(key_id))

    if not success:
        return {"error": "Failed to delete key"}, 400

    return redirect(url_for("dashboard.dashboard"))
