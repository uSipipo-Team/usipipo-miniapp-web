# uSipipo Mini App Web - Project Context

## 📋 Overview

**usipipo-miniapp-web** is the Telegram Mini App web interface for the uSipipo VPN ecosystem. It provides a modern web UI that runs inside Telegram for VPN key management, payments, and account settings.

**Current Version:** v0.1.0  
**Status:** Pending Development  
**Framework:** Flask 3+

---

## 🏗️ Architecture

### Project Structure

```
src/
├── __init__.py
├── __main__.py
├── core/
│   ├── config/
│   │   └── settings.py       # Pydantic settings
│   └── domain/
│       └── entities/         # Domain entities (from commons)
├── features/
│   ├── auth/
│   │   ├── __init__.py
│   │   ├── auth_service.py   # Telegram auth validation
│   │   └── auth_routes.py    # Auth endpoints
│   ├── dashboard/
│   │   ├── __init__.py
│   │   └── dashboard_routes.py
│   ├── keys/
│   │   ├── __init__.py
│   │   ├── key_service.py
│   │   └── key_routes.py     # VPN key CRUD
│   └── payments/
│       ├── __init__.py
│       ├── payment_service.py
│       └── payment_routes.py
├── infrastructure/
│   ├── api/
│   │   └── backend_client.py # HTTP client to backend
│   └── web/
│       ├── app.py            # Flask app factory
│       ├── templates/        # Jinja2 templates
│       └── static/           # CSS, JS, images
└── shared/
    ├── __init__.py
    └── utils.py              # Utilities
```

### Communication Flow

```
┌──────────────┐     ┌───────────────────┐     ┌────────────────┐
│   Telegram   │────▶│ usipipo-miniapp   │────▶│ usipipo-backend│
│  Mini App    │◀────│      -web         │◀────│     (API)      │
└──────────────┘     └───────────────────┘     └────────────────┘
```

### Authentication Flow

```
1. User opens Mini App in Telegram
2. Mini App sends initData to /auth/telegram
3. Backend validates initData with Telegram
4. Backend returns JWT token
5. Mini App stores JWT in localStorage
6. All subsequent requests include JWT in Authorization header
```

---

## 🚀 Building and Running

### Prerequisites

- Python 3.13+
- uv package manager
- Telegram Bot Token (for Mini App)

### Local Development

```bash
cd usipipo-miniapp-web

# Install dependencies
uv sync --dev

# Configure environment
cp example.env .env
# Edit .env with BACKEND_URL and TELEGRAM_BOT_TOKEN

# Run tests
uv run pytest

# Start development server
uv run python -m src

# Or with auto-reload
uv run flask --app src.main run --debug --port 5000
```

### Docker

```bash
# Build
docker build -t usipipo-miniapp-web .

# Run
docker run --env-file .env -p 5000:5000 usipipo-miniapp-web
```

### Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `BACKEND_URL` | Backend API URL | ✅ |
| `TELEGRAM_BOT_TOKEN` | Bot token for Mini App validation | ✅ |
| `SECRET_KEY` | Flask secret key | ✅ |
| `APP_ENV` | Environment (development/production) | ❌ |
| `DEBUG` | Enable debug mode | ❌ |
| `PORT` | Server port | ❌ (default: 5000) |

---

## 🧪 Testing

### Run Tests

```bash
# All tests
uv run pytest

# With coverage
uv run pytest --cov=src --cov-report=html

# Specific test file
uv run pytest tests/features/test_auth.py -v
```

### Test Structure

```
tests/
├── unit/
│   ├── test_services/
│   ├── test_utils/
│   └── test_templates/
├── integration/
│   └── test_backend_client.py
└── conftest.py
```

---

## 📦 Planned Features

### Authentication

| Feature | Description | Status |
|---------|-------------|--------|
| Telegram Login | Validate initData from Telegram | ⏳ |
| JWT Storage | Store token in localStorage | ⏳ |
| Session Refresh | Auto-refresh expired tokens | ⏳ |

### Dashboard

| Feature | Description | Status |
|---------|-------------|--------|
| Usage Overview | Display data usage stats | ⏳ |
| Active Keys | List active VPN keys | ⏳ |
| Subscription Status | Show current plan | ⏳ |

### VPN Key Management

| Feature | Description | Status |
|---------|-------------|--------|
| Create Key | Generate new VPN key | ⏳ |
| Delete Key | Remove existing key | ⏳ |
| Reset Usage | Reset data counter | ⏳ |
| View Config | Show connection config | ⏳ |

### Payments

| Feature | Description | Status |
|---------|-------------|--------|
| View Plans | Show subscription plans | ⏳ |
| Crypto Payment | Pay with cryptocurrency | ⏳ |
| Telegram Stars | Pay with Telegram Stars | ⏳ |
| Payment History | List past payments | ⏳ |

### Settings

| Feature | Description | Status |
|---------|-------------|--------|
| Profile | Edit user profile | ⏳ |
| Notifications | Manage notification preferences | ⏳ |
| Support | Create support ticket | ⏳ |

---

## 🔧 Development Conventions

### Code Style

- **Line Length:** 100 characters
- **Quote Style:** Double quotes
- **Indent:** 4 spaces
- **Type Hints:** Required for all public functions

### Route Pattern

```python
from flask import Blueprint, render_template, request, jsonify
from typing import Tuple

keys_bp = Blueprint('keys', __name__, url_prefix='/keys')

@keys_bp.route('/')
def list_keys():
    """List all user VPN keys"""
    return render_template('keys/list.html')

@keys_bp.route('/create', methods=['POST'])
def create_key():
    """Create new VPN key"""
    data = request.json
    # Call backend API
    return jsonify({'success': True})
```

### Backend Client Pattern

```python
import httpx
from typing import Optional, Dict

class BackendClient:
    def __init__(self, base_url: str):
        self.base_url = base_url
    
    async def get(self, path: str, token: Optional[str] = None) -> Dict:
        """Make GET request to backend"""
        headers = {}
        if token:
            headers['Authorization'] = f'Bearer {token}'
        
        async with httpx.AsyncClient() as client:
            response = await client.get(
                f"{self.base_url}{path}",
                headers=headers
            )
            return response.json()
```

### Template Pattern

```html
<!-- templates/dashboard.html -->
{% extends "base.html" %}

{% block title %}Dashboard{% endblock %}

{% block content %}
<div class="dashboard">
    <h1>Welcome, {{ user.username }}!</h1>
    <div class="stats">
        <div class="stat-card">
            <h3>Data Used</h3>
            <p>{{ usage.used_gb }} GB</p>
        </div>
    </div>
</div>
{% endblock %}
```

---

## 📁 Key Files

| File | Purpose |
|------|---------|
| `src/main.py` | Flask app entry |
| `src/__main__.py` | Python module entry |
| `src/features/` | Feature modules |
| `src/infrastructure/api/` | Backend HTTP client |
| `src/infrastructure/web/` | Flask app, templates |
| `pyproject.toml` | Project configuration |

---

## 🔗 Dependencies

### Runtime

- `usipipo-commons>=0.1.0`
- `flask>=3.0.0`
- `requests>=2.31.0`
- `pydantic-settings>=2.0.0`
- `python-dotenv>=1.0.0`

### Development

- `pytest>=8.0.0`
- `pytest-flask>=1.3.0`
- `pytest-cov>=4.0.0`
- `mypy>=1.0.0`
- `ruff>=0.1.0`
- `pre-commit>=3.6.0`

---

## 📚 Documentation

- [Architecture](docs/ARCHITECTURE.md)
- [Deployment](docs/DEPLOYMENT.md)

---

## 🔗 Links

- **GitHub:** https://github.com/uSipipo-Team/usipipo-miniapp-web
- **Backend:** ../usipipo-backend/QWEN.md
- **Telegram Bot:** ../usipipo-telegram-bot/QWEN.md
- **Migration Tracker:** ../plans/MIGRATION-PROGRESS.md

---

**Last Updated:** 2026-03-21  
**Maintained By:** uSipipo Team <dev@usipipo.com>
