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
                sh '''
                    test -f Dockerfile
                    podman build -t jenkins-flask-app .
                '''
            }
        }

        stage('Deploy') {
            steps {
                sh '''
                    podman rm -f flask-container || true
                    podman run -d \
                    --name flask-container \
                    -p 5000:5000 \
                    jenkins-flask-app
                '''
            }
        }
    }
}
