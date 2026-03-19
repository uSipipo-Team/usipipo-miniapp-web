# Architecture

## Overview

Mini App Web para el ecosistema uSipipo, diseñada para ejecutarse dentro de Telegram como Mini App.

## Tech Stack

- **Framework:** Flask 3+
- **Package Manager:** uv
- **Shared Library:** usipipo-commons
- **HTTP Client:** requests

## Project Structure

```
src/
├── __init__.py
├── __main__.py
├── core/
│   ├── config/          # Configuración
│   └── domain/          # Entidades del dominio
├── features/
│   ├── auth/            # Autenticación
│   ├── dashboard/       # Dashboard principal
│   ├── keys/            # Gestión de claves VPN
│   └── payments/        # Pagos
├── infrastructure/
│   ├── api/             # Cliente HTTP hacia backend
│   └── web/             # App Flask, templates, static
└── shared/              # Utilidades compartidas
```

## Dependencies

- `usipipo-commons`: Entidades y schemas compartidos
- `flask`: Web framework
- `requests`: HTTP client para comunicar con backend
- `pydantic-settings`: Configuración

## Communication Flow

```
Telegram Mini App → usipipo-miniapp-web → usipipo-backend → PostgreSQL
```

1. Usuario abre Mini App en Telegram
2. MiniApp envía initData para autenticación
3. Backend valida initData y retorna JWT
4. MiniApp usa JWT para todas las requests al backend
