# Features

## Auth

### Login con Telegram
- **Route:** `GET /auth/login`
- **Descripción:** Muestra página de login con botón de Telegram
- **Template:** `auth/login.html`

### Autenticación
- **Route:** `POST /auth/telegram`
- **Descripción:** Valida initData con backend y obtiene JWT
- **Redirección:** `/dashboard`

### Logout
- **Route:** `GET /auth/logout`
- **Descripción:** Elimina cookie JWT y redirige a login

---

## Dashboard

### Dashboard Principal
- **Route:** `GET /dashboard`
- **Descripción:** Muestra resumen de usuario, consumo y claves
- **Auth:** Requerida
- **Template:** `dashboard/index.html`

---

## Keys

### Nueva Clave
- **Route:** `GET /keys/new`
- **Descripción:** Formulario para crear clave VPN
- **Auth:** Requerida
- **Template:** `keys/new.html`

### Crear Clave
- **Route:** `POST /keys/`
- **Descripción:** Crea clave VPN en backend
- **Auth:** Requerida

### Detalle de Clave
- **Route:** `GET /keys/<key_id>`
- **Descripción:** Muestra detalles y config de clave
- **Auth:** Requerida
- **Template:** `keys/detail.html`

### Eliminar Clave
- **Route:** `DELETE /keys/<key_id>`
- **Descripción:** Elimina clave VPN
- **Auth:** Requerida

---

## Payments

### Comprar GB
- **Route:** `GET /payments/buy`
- **Descripción:** Muestra opciones de compra
- **Auth:** Requerida
- **Template:** `payments/buy.html`

### Crear Pago Crypto
- **Route:** `POST /payments/crypto`
- **Descripción:** Crea pago con criptomoneda
- **Auth:** Requerida

### Detalle de Pago
- **Route:** `GET /payments/crypto/<payment_id>`
- **Descripción:** Muestra QR y dirección para pago
- **Auth:** Requerida
- **Template:** `payments/detail.html`
