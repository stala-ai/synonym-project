
pipeline {
    agent any

    triggers {
        pollSCM('H/1 * * * *')
    }

    options {
        skipDefaultCheckout(true)
    }

    stages {
        stage('Download Project') {
            steps {
                checkout scm
            }
pipeline {
    agent any

    triggers {
        pollSCM('H/1 * * * *')
        cron('H/2 * * * *')
    }

    options {
        skipDefaultCheckout(true)
    }

    stages {
        stage('Download Project') {
            steps {
                checkout scm
            }
        }

        stage('Check Python') {
            steps {
                sh 'python3 --version'
                sh 'python3 -m py_compile app.py build_database.py'
            }
        }

        stage('Build Docker Image') {
            steps {
                sh 'docker build -t synonym-app .'
            }
        }

        stage('Deploy Application') {
            steps {
                sh 'docker rm -f synonym-container || true'
                sh 'docker run -d --name synonym-container -p 5000:5000 synonym-app'
            }
        }
    }

    post {
        success {
            echo 'Application deployed successfully!'
        }
        failure {
            echo 'Deployment failed. Check the console output.'
        }
    }
}

        }

        stage('Check Python') {
            steps {
                sh 'python3 --version'
                sh 'python3 -m py_compile app.py build_database.py'
            }
        }

        stage('Build Docker Image') {
            steps {
                sh 'docker build -t synonym-app .'
            }
        }

        stage('Deploy Application') {
            steps {
                sh 'docker rm -f synonym-container || true'
                sh 'docker run -d --name synonym-container -p 5000:5000 synonym-app'
            }
        }
    }

    post {
        success {
            echo 'Application deployed successfully!'
        }
        failure {
            echo 'Deployment failed. Check the console output.'
        }
    }
}
