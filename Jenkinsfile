
pipeline {
    agent any

    environment {
        PYTHON = 'C:\\Users\\Thilipkumar\\AppData\\Local\\Python\\pythoncore-3.15-64\\python.exe'
    }

    stages {

        stage('Checkout') {
            steps {
                echo 'GitHub repository downloaded successfully'
            }
        }

        stage('Check Python') {
            steps {
                bat '"%PYTHON%" --version'
            }
        }

        stage('Create Virtual Environment') {
            steps {
                bat '"%PYTHON%" -m venv .venv'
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
