#!/usr/bin/env bash
# Déploiement de MyLinks sur le VPS. À lancer sur le serveur, depuis n'importe où :
#   bash /var/www/tag-link/scripts/deploy.sh
# Le workflow GitHub « Deploy to Hostinger VPS » exécute exactement ce script.
set -euo pipefail

cd "$(dirname "$0")/.."
SITE_URL="${SITE_URL:-https://mylinks.fun}"

echo "==> Mise à jour du code"
git fetch --quiet origin main
git merge --ff-only origin/main

touch .env
set_env() { # set_env CLE VALEUR : remplace ou ajoute la ligne
  sed -i "/^$1=/d" .env
  echo "$1=$2" >> .env
}

echo "==> Configuration"
set_env VITE_API_URL "$SITE_URL/api"
if ! grep -qE '^SECRET_KEY=.{32,}' .env || grep -q 'change-this' .env; then
  echo "    SECRET_KEY générée (tout le monde sera déconnecté une fois)"
  set_env SECRET_KEY "$(python3 -c 'import secrets; print(secrets.token_urlsafe(48))')"
fi
grep -qE '^NEO4J_PASSWORD=.{8,}' .env || { echo "ERREUR : NEO4J_PASSWORD manquant ou trop court dans .env" >&2; exit 1; }

if docker compose version >/dev/null 2>&1; then DC="docker compose"; else DC="docker-compose"; fi

echo "==> Construction et démarrage"
$DC up -d --build --remove-orphans

echo "==> Vérification locale"
ok=0
for _ in $(seq 1 30); do
  front=$(curl -s -o /dev/null -w '%{http_code}' http://localhost:8080/ || true)
  api=$(curl -s -o /dev/null -w '%{http_code}' http://localhost:8001/api/auth/me || true)
  echo "    front=$front api=$api"
  if [ "$front" = "200" ] && [ "$api" = "401" ]; then ok=1; break; fi
  sleep 5
done
if [ "$ok" != 1 ]; then
  echo "ERREUR : le site ne répond pas correctement. Journaux :" >&2
  $DC ps >&2
  $DC logs --tail=40 backend frontend >&2
  exit 1
fi

docker image prune -f >/dev/null
echo "==> Déployé. Test public : curl -I $SITE_URL/"
