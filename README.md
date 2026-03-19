# usipipo-miniapp-web

> Mini App Web para el ecosistema uSipipo (Telegram Mini App)

## Estado

- [x] En desarrollo
- [ ] Alpha
- [ ] Beta
- [ ] Producción

## Documentación

- [Architecture](docs/ARCHITECTURE.md)
- [Features](docs/FEATURES.md)
- [Deployment](docs/DEPLOYMENT.md)

## Desarrollo

```bash
# Clonar
git clone https://github.com/uSipipo-Team/usipipo-miniapp-web.git
cd usipipo-miniapp-web

# Instalar dependencias
uv sync --dev

# Configurar entorno
cp example.env .env

# Ejecutar tests
uv run pytest

# Ejecutar MiniApp
uv run python -m src
```

## Docker

```bash
# Build
docker build -t usipipo-miniapp-web .

# Ejecutar
docker run --env-file .env -p 5000:5000 usipipo-miniapp-web
```

## License

MIT © uSipipo
