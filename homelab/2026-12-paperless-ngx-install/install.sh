#!/bin/sh
# Fetch the official Paperless-ngx Compose files (PostgreSQL + Tika variant),
# pin the image version and start the stack.
set -e
mkdir -p /opt/paperless && cd /opt/paperless
B=https://raw.githubusercontent.com/paperless-ngx/paperless-ngx/main/docker/compose
wget "$B/docker-compose.postgres-tika.yml" -O docker-compose.yml
wget "$B/docker-compose.env" -O docker-compose.env
wget "$B/.env" -O .env

# Generate a secret key and put it into docker-compose.env (see env.example)
python3 -c "import secrets; print(secrets.token_urlsafe(64))"

# Pin the image instead of ":latest" (adjust to the current release)
sed -i 's|paperless-ngx:latest|paperless-ngx:3.5.1|' docker-compose.yml

docker compose pull
docker compose up -d
docker compose ps
