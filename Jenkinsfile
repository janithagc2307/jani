
pipeline {
    agent any

    environment {
        REGISTRY = "localhost:5000"
        IMAGE_NAME = "anil-demo-app"
        DOCKER = "C:\\Users\\tejas\\AppData\\Local\\Programs\\DockerDesktop\\resources\\bin\\docker.exe"
    }

    stages {
        stage('1. Checkout Code') {
            steps {
                checkout scm
            }
        }

        stage('2. Application Build & Test') {
            steps {
                bat 'python -m py_compile app.py'
            }
        }

        stage('3. Build & Tag Docker Image') {
            steps {
                bat '''
                    "%DOCKER%" build -t localhost:5000/anil-demo-app:%BUILD_NUMBER% -t localhost:5000/anil-demo-app:latest .
                '''
            }
        }

        stage('4. Push Image to Registry') {
            steps {
                bat '''
                    "%DOCKER%" push localhost:5000/anil-demo-app:%BUILD_NUMBER%
                    "%DOCKER%" push localhost:5000/anil-demo-app:latest
                '''
            }
        }
    }

    post {
        success {
            echo "Pipeline succeeded! Docker image built and pushed successfully."
        }
    }
}
