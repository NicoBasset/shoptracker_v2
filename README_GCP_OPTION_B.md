# ShopTracker — Plantilla lista para Google Cloud (Opción B)

Esta plantilla trae:
- backend/ (Flask) con Dockerfile para Cloud Run
- db.py preparado para Cloud SQL Connector o URLs tradicionales
- frontend/ con llamadas a /api (compatible con rewrite)
- firebase.json con rewrite /api/** → servicio Cloud Run
- sql/init.sql (placeholder)

## Despliegue (resumen)
1) Cloud SQL (Postgres): ejecuta `sql/init.sql` en tu instancia.
2) Backend (Cloud Run):
   ```bash
   gcloud builds submit --tag us-central1-docker.pkg.dev/TU_PROYECTO/shoptracker/api:v1 backend
   gcloud run deploy shoptracker-api --image us-central1-docker.pkg.dev/TU_PROYECTO/shoptracker/api:v1      --region us-central1 --allow-unauthenticated      --set-env-vars CLOUD_SQL_CONNECTION_NAME=PROYECTO:REGION:INSTANCIA,DB_USER=usuario,DB_PASS=clave,AUTH_DB_NAME=authdb,DATA_DB_NAME=datadb,MAIL_BACKEND=console,MAIL_FROM=notificaciones@shoptracker.test
   ```
3) Frontend (Firebase Hosting):
   ```bash
   npm i -g firebase-tools
   firebase login
   firebase init hosting  # public: frontend ; SPA: N
   firebase deploy
   ```
4) En Cloud Run, añade `CORS_ORIGINS` con tu URL de Firebase (https://TU-PROYECTO.web.app).

Ahora reemplaza la API de ejemplo con tus endpoints reales.
