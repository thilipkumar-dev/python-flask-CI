pipeline {
    agent any

    stages {

        stage('Checkout') {
            steps {
                echo 'Downloading Python project from GitHub'
            }
        }

        stage('Create Virtual Environment') {
            steps {
                bat 'python -m venv .venv'
            }
        }

        stage('Install Dependencies') {
            steps {
                bat '.venv\\Scripts\\python.exe -m pip install -r requirements.txt'
            }
        }

        stage('Run Pytest') {
            steps {
                bat '.venv\\Scripts\\python.exe -m pytest -v --junitxml=test-results.xml'
            }
        }
    }

    post {
        always {
            junit allowEmptyResults: true, testResults: 'test-results.xml'
        }

        success {
            echo 'Python CI Pipeline Completed Successfully!'
        }

        failure {
            echo 'Python CI Pipeline Failed!'
        }
    }
}
