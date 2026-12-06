---
title: "005-36 reset password"
lane: qa
created: 2026-12-06T21:10:00+01:00
updated: 2026-12-06T21:10:00+01:00
description: "reset password"
labels: [back]
priority: medium
sortOrder: 503600
---
<!-- BEGIN KANBAN DEPENDENCIES -->
Dépendances : aucune
<!-- END KANBAN DEPENDENCIES -->

## Conversation

### user

Repris du `TODO.md` (section « TODO »), état d'origine : non coché.

reset password

### agent

### agent

Endpoints `POST /auth/forgot-password` (réponse identique que l'adresse existe ou non) et `POST /auth/reset-password` (jeton signé de 30 min, à usage unique car lié à l'empreinte du hash). Page `/reset-password` côté front, avec le formulaire de nouveau mot de passe quand le lien porte un jeton. L'envoi passe par SMTP : renseigner `SMTP_HOST`, `SMTP_PORT`, `SMTP_USER`, `SMTP_PASSWORD`, `SMTP_FROM` et `APP_URL` dans le `.env` du VPS, sinon aucun mail ne part.
Au passage : le changement de mot de passe par `PUT /users/{id}` écrivait le mot de passe en clair dans une mauvaise propriété (connexion impossible ensuite) ; il enregistre maintenant le hash bcrypt.
