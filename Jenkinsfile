pipeline {
    agent any

    options {
        skipDefaultCheckout(true)
        timestamps()
    }

    environment {
        IMAGE_NAME = 'jenkins-flask-app'
        CONTAINER_NAME = 'flask-web-app'
    }

    stages {

        stage('Checkout') {
            steps {
                checkout scm
                echo 'Source code checked out successfully'
            }
        }

        stage('Build') {
            steps {
                sh '''
                    echo "Checking Python application..."
                    python3 -m py_compile app.py
                    echo "Python compilation successful"
                '''
            }
        }

        stage('Install Dependencies') {
            steps {
                sh '''
                    python3 -m pip --version
                '''
            }
        }

        stage('Test') {
            steps {
                sh '''
                    echo "Checking project files..."

                    test -f app.py
                    test -f requirements.txt
                    test -f Dockerfile

                    echo "All required files are present"
                '''
            }
        }

        stage('Build Container Image') {
            steps {
                sh '''
                    podman build -t ${IMAGE_NAME}:latest -f Dockerfile .
                '''
            }
        }

        stage('Deploy') {
            steps {
                sh '''
                    podman rm -f ${CONTAINER_NAME} || true

                    podman run -d \
                        --name ${CONTAINER_NAME} \
                        -p 5000:5000 \
                        ${IMAGE_NAME}:latest

                    echo "Application deployed successfully"
                '''
            }
        }

        stage('Verify Deployment') {
            steps {
                sh '''
                    podman ps
                    echo "Deployment verification completed"
                '''
            }
        }
    }

    post {
        success {
            echo 'CI/CD PIPELINE COMPLETED SUCCESSFULLY!'
        }

        failure {
            echo 'CI/CD PIPELINE FAILED. Check console output.'
        }
    }
}
