#!/bin/sh
# Apply the configuration and verify that the container really sees the values.
# Prints only whether each variable is set, never the secret itself.
set -eu
docker compose up -d
for v in ENTRA_ID_CLIENT_ID ENTRA_ID_TENANT_ID ENTRA_ID_CLIENT_SECRET; do
  if docker compose exec -T redmine sh -c "[ -n \"\$$v\" ]"; then
    echo "$v: set"
  else
    echo "$v: NOT set"
  fi
done
