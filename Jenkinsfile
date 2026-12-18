pipeline {
    agent any

    stages {

        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Build') {
            steps {
                sh 'python3 -m py_compile app.py'
            }
        }

        stage('Build Container Image') {
            steps {
                sh 'podman build -t jenkins-flask-app .'
            }
        }

        stage('Deploy') {
            steps {
                sh 'podman rm -f jenkins-flask-app || true'
                sh 'podman run -d --name jenkins-flask-app -p 5000:5000 jenkins-flask-app'
            }
        }
    }
}
