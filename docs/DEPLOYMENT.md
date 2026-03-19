# Deployment

## Local Development

```bash
# Clonar repositorio
git clone https://github.com/uSipipo-Team/usipipo-miniapp-web.git
cd usipipo-miniapp-web

# Instalar dependencias
uv sync --dev

# Configurar entorno
cp example.env .env
# Editar .env con BACKEND_URL correcto

# Ejecutar
uv run python -m src
```

## Docker

```bash
# Build
docker build -t usipipo-miniapp-web .

# Ejecutar
docker run --env-file .env -p 5000:5000 usipipo-miniapp-web
```

## Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `FLASK_ENV` | Environment | development |
| `FLASK_DEBUG` | Debug mode | true |
| `SECRET_KEY` | Secret key for sessions | Required |
| `BACKEND_URL` | Backend API URL | http://localhost:8000/api/v1 |
| `APP_ENV` | Application environment | development |
| `DEBUG` | Debug flag | true |
| `LOG_LEVEL` | Logging level | INFO |

## Production Deployment

TBD
