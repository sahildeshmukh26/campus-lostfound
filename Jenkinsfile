pipeline {
  agent any
  environment { DB_PASSWORD = credentials('lostfound-db-password') }
  stages {
    stage('Checkout') { steps { checkout scm } }
    stage('Build Images') { steps { sh 'docker compose build' } }
    stage('Deploy') {
      steps { sh 'docker compose down || true && docker compose up -d' }
    }
    stage('Health Check') {
      steps { sh 'sleep 20 && curl -f http://localhost/api/health' }
    }
  }
}
