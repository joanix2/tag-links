# Déploiement

## Déployer à la main

Sur le serveur, une seule commande (c'est aussi ce que fait le workflow) :

```bash
bash /var/www/tag-link/scripts/deploy.sh
```

Le script met le code à jour, règle `VITE_API_URL`, génère une `SECRET_KEY` si besoin, reconstruit les conteneurs,
vérifie que le front répond 200 et l'API 401, et affiche les journaux en cas d'échec.

## Chaîne

1. Une pull request est fusionnée dans `main`.
2. Le workflow **CI** (`.github/workflows/ci.yml`) tourne sur `main`.
3. S'il est vert, le workflow **Deploy to Hostinger VPS** (`.github/workflows/deploy.yml`) se connecte au VPS en SSH,
   met à jour le dépôt, fixe `VITE_API_URL=https://mylinks.fun/api` dans `.env`, puis lance
   `docker compose up -d --build`.
4. Un contrôle final vérifie que https://mylinks.fun répond 200 et que `/api/auth/me` répond 401 sans jeton.

Déclenchement manuel : onglet Actions, « Deploy to Hostinger VPS », Run workflow.

## Secrets GitHub à définir (Settings, Secrets and variables, Actions)

| Secret | Valeur |
|---|---|
| `VPS_HOST` | 148.230.113.134 |
| `VPS_USERNAME` | utilisateur SSH (probablement `root`) |
| `VPS_SSH_KEY` | clé privée dont la clé publique est dans `~/.ssh/authorized_keys` du VPS |
| `VPS_PROJECT_PATH` | dossier du `docker-compose.yml` sur le VPS (défaut : `/var/www/tag-link`) |

## Variables du `.env` du VPS

`NEO4J_PASSWORD` et `SECRET_KEY` doivent être de vraies valeurs aléatoires : avec la valeur par défaut de
`SECRET_KEY`, n'importe qui peut forger un jeton de connexion. `python3 -c "import secrets; print(secrets.token_urlsafe(48))"`
en génère une. Changer `SECRET_KEY` déconnecte tout le monde, ce qui est voulu.

## Reverse proxy (Nginx Proxy Manager)

Le proxy n'est pas versionné dans ce dépôt. Configuration attendue dans Nginx Proxy Manager, pour
`mylinks.fun` (certificat Let's Encrypt, « Force SSL » et HTTP/2 activés) :

| Chemin | Destination |
|---|---|
| `/` (hôte principal) | `http://<hôte docker>:8080` (conteneur `tag-link-frontend`) |
| `/api` (Custom location) | `http://<hôte docker>:8001` (conteneur `tag-link-backend`, port interne 8000) |

Dans la Custom location `/api`, laisser « Forward Path » vide pour que `/api/...` arrive tel quel au backend
(les routes du backend portent déjà le préfixe `/api`). Les photos de profil sont servies sous `/api/assets`.

Si NPM tourne dans un conteneur sur le même réseau Docker, utiliser les noms de service
(`tag-link-frontend:80`, `tag-link-backend:8000`) plutôt que les ports publiés, et ne plus publier 8001 ni 8080.

Vérification après un changement :

```bash
curl -I https://mylinks.fun/                 # 200
curl -i https://mylinks.fun/api/auth/me      # 401 sans jeton
```
