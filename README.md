# Campus Lost & Found – 3-Tier Web App
Frontend (Nginx + HTML/JS) → Backend (Flask + Gunicorn) → Database (MySQL 8), all in Docker Compose.
CI/CD: GitHub → Jenkins → Docker Compose on AWS EC2.

Run locally: `cp .env.example .env && docker compose up -d --build`, then open http://localhost
