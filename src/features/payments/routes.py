"""Payments routes."""

from flask import Blueprint, request, render_template, redirect, url_for, flash

from src.features.auth.middleware import require_auth

payments_bp = Blueprint("payments", __name__, url_prefix="/payments")


@payments_bp.route("/buy")
@require_auth
def buy_gb_page():
    """Página para comprar GB."""
    backend = request.state.backend
    usage = backend.billing.get_usage()

    return render_template("payments/buy.html", usage=usage)


@payments_bp.route("/crypto", methods=["POST"])
@require_auth
def create_crypto_payment():
    """Crea pago con criptomoneda."""
    backend = request.state.backend

    amount_usd = float(request.form.get("amount_usd"))
    gb_purchased = float(request.form.get("gb_purchased"))

    payment = backend.payments.create_crypto_payment(
        amount_usd=amount_usd,
        gb_purchased=gb_purchased,
        network="BSC",
    )

    if not payment:
        flash("Failed to create payment", "error")
        return redirect(url_for("payments.buy_gb_page"))

    return redirect(url_for("payments.payment_detail", payment_id=payment["id"]))


@payments_bp.route("/crypto/<payment_id>")
@require_auth
def payment_detail(payment_id: str):
    """Detalle de pago con QR."""
    backend = request.state.backend

    payment = backend.payments.get_payment(payment_id)

    if not payment:
        flash("Payment not found", "error")
        return redirect(url_for("payments.buy_gb_page"))

    return render_template("payments/detail.html", payment=payment)
