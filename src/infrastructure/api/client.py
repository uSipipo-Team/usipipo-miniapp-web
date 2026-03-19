"""Cliente HTTP para comunicar con el backend."""

import requests
from typing import Optional, Dict, Any, List
from uuid import UUID


class BackendClient:
    """Cliente HTTP para comunicar con el backend desde MiniApp."""

    def __init__(self, base_url: str, jwt_token: str):
        self.base_url = base_url
        self.session = requests.Session()
        self.session.headers.update(
            {
                "Authorization": f"Bearer {jwt_token}",
                "Content-Type": "application/json",
            }
        )
        self.timeout = 30.0

        # Endpoints
        self.auth = AuthEndpoint(self)
        self.users = UsersEndpoint(self)
        self.vpn = VpnEndpoint(self)
        self.payments = PaymentsEndpoint(self)
        self.billing = BillingEndpoint(self)

    def close(self):
        """Cierra el cliente HTTP."""
        self.session.close()


class AuthEndpoint:
    """Endpoints de autenticación del backend."""

    def __init__(self, client: BackendClient):
        self.client = client

    def authenticate_telegram(self, init_data: str) -> Optional[Dict[str, Any]]:
        """
        Autentica con Telegram initData.

        Retorna: {"access_token": "...", "user_id": "..."}
        """
        try:
            response = self.client.session.post(
                f"{self.client.base_url}/auth/telegram",
                json={"init_data": init_data},
                timeout=self.client.timeout,
            )
            if response.status_code == 200:
                return response.json()
        except requests.RequestException:
            pass
        return None


class UsersEndpoint:
    """Endpoints de usuarios del backend."""

    def __init__(self, client: BackendClient):
        self.client = client

    def get_me(self) -> Optional[Dict[str, Any]]:
        """Obtiene perfil del usuario."""
        try:
            response = self.client.session.get(
                f"{self.client.base_url}/users/me",
                timeout=self.client.timeout,
            )
            if response.status_code == 200:
                return response.json()
        except requests.RequestException:
            pass
        return None

    def update_me(self, data: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """Actualiza perfil del usuario."""
        try:
            response = self.client.session.put(
                f"{self.client.base_url}/users/me",
                json=data,
                timeout=self.client.timeout,
            )
            if response.status_code == 200:
                return response.json()
        except requests.RequestException:
            pass
        return None


class VpnEndpoint:
    """Endpoints de VPN del backend."""

    def __init__(self, client: BackendClient):
        self.client = client

    def list_keys(self) -> List[Dict[str, Any]]:
        """Lista claves VPN del usuario."""
        try:
            response = self.client.session.get(
                f"{self.client.base_url}/vpn/keys",
                timeout=self.client.timeout,
            )
            if response.status_code == 200:
                return response.json()
        except requests.RequestException:
            pass
        return []

    def create_key(
        self,
        name: str,
        vpn_type: str,
        data_limit_gb: float = 5.0,
    ) -> Optional[Dict[str, Any]]:
        """Crea nueva clave VPN."""
        try:
            response = self.client.session.post(
                f"{self.client.base_url}/vpn/keys",
                json={
                    "name": name,
                    "vpn_type": vpn_type,
                    "data_limit_gb": data_limit_gb,
                },
                timeout=self.client.timeout,
            )
            if response.status_code == 201:
                return response.json()
        except requests.RequestException:
            pass
        return None

    def get_key(self, key_id: UUID) -> Optional[Dict[str, Any]]:
        """Obtiene detalles de una clave."""
        try:
            response = self.client.session.get(
                f"{self.client.base_url}/vpn/keys/{key_id}",
                timeout=self.client.timeout,
            )
            if response.status_code == 200:
                return response.json()
        except requests.RequestException:
            pass
        return None

    def delete_key(self, key_id: UUID) -> bool:
        """Elimina clave VPN."""
        try:
            response = self.client.session.delete(
                f"{self.client.base_url}/vpn/keys/{key_id}",
                timeout=self.client.timeout,
            )
            return response.status_code == 204
        except requests.RequestException:
            return False

    def get_key_config(self, key_id: UUID) -> Optional[str]:
        """Obtiene configuración de clave."""
        try:
            response = self.client.session.get(
                f"{self.client.base_url}/vpn/keys/{key_id}/config",
                timeout=self.client.timeout,
            )
            if response.status_code == 200:
                data = response.json()
                return data.get("config")
        except requests.RequestException:
            pass
        return None


class PaymentsEndpoint:
    """Endpoints de pagos del backend."""

    def __init__(self, client: BackendClient):
        self.client = client

    def create_crypto_payment(
        self,
        amount_usd: float,
        gb_purchased: float,
        network: str = "BSC",
    ) -> Optional[Dict[str, Any]]:
        """Crea pago con criptomoneda."""
        try:
            response = self.client.session.post(
                f"{self.client.base_url}/payments/crypto",
                json={
                    "amount_usd": amount_usd,
                    "gb_purchased": gb_purchased,
                    "network": network,
                },
                timeout=self.client.timeout,
            )
            if response.status_code == 201:
                return response.json()
        except requests.RequestException:
            pass
        return None

    def create_stars_payment(
        self,
        amount_usd: float,
        gb_purchased: float,
    ) -> Optional[Dict[str, Any]]:
        """Crea pago con Telegram Stars."""
        try:
            response = self.client.session.post(
                f"{self.client.base_url}/payments/stars",
                json={
                    "amount_usd": amount_usd,
                    "gb_purchased": gb_purchased,
                },
                timeout=self.client.timeout,
            )
            if response.status_code == 201:
                return response.json()
        except requests.RequestException:
            pass
        return None

    def get_history(self) -> List[Dict[str, Any]]:
        """Obtiene historial de pagos."""
        try:
            response = self.client.session.get(
                f"{self.client.base_url}/payments/history",
                timeout=self.client.timeout,
            )
            if response.status_code == 200:
                return response.json()
        except requests.RequestException:
            pass
        return []

    def get_payment(self, payment_id: str) -> Optional[Dict[str, Any]]:
        """Obtiene detalle de pago."""
        try:
            response = self.client.session.get(
                f"{self.client.base_url}/payments/{payment_id}",
                timeout=self.client.timeout,
            )
            if response.status_code == 200:
                return response.json()
        except requests.RequestException:
            pass
        return None


class BillingEndpoint:
    """Endpoints de billing del backend."""

    def __init__(self, client: BackendClient):
        self.client = client

    def get_usage(self) -> Optional[Dict[str, Any]]:
        """Obtiene consumo de datos."""
        try:
            response = self.client.session.get(
                f"{self.client.base_url}/billing/usage",
                timeout=self.client.timeout,
            )
            if response.status_code == 200:
                return response.json()
        except requests.RequestException:
            pass
        return None
