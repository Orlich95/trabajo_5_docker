# API FastAPI con Docker

Proyecto correspondiente al Trabajo Práctico 5.

## Descripción

Este proyecto implementa una API REST sencilla en FastAPI para la gestión de usuarios y productos.  
La aplicación fue contenerizada con Docker y publicada en DockerHub.

## Endpoints disponibles

- `GET /`
- `POST /users/`
- `GET /users/{user_id}`
- `POST /products/`
- `GET /products/`

## Requisitos

- Python 3.11
- Docker Desktop
- Cuenta en DockerHub

## Instalación local

1. Instalar dependencias:

```bash
pip install -r requirements.txt