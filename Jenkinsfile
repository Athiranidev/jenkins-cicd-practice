pipeline {
    agent any

    stages {
        stage('Hello') {
            steps {
                echo 'Hello from my first Jenkins Pipeline!'
            }
        }

        stage('System Information') {
            steps {
                sh 'whoami'
                sh 'date'
            }
        }

        stage('Environment Variables') {
            steps {
                echo "Build Number: ${env.BUILD_NUMBER}"
                echo "Job Name: ${env.JOB_NAME}"
                echo "Workspace: ${env.WORKSPACE}"
            }
        }

        stage('Build') {
            steps {
                echo 'Validating Python application...'
                sh 'python3 -m py_compile sample-app/app.py'
            }
        }

        stage('Test') {
            steps {
                echo 'Running automated tests...'
                sh 'cd sample-app && python3 -m unittest -v test_app.py'
            }
        }
    }
    post {
        success {
            echo 'Pipeline completed successfully!'
        }
        failure {
            echo 'Pipeline failed! Please check the logs.'
        }
        always {
            echo 'Pipeline execution finished.'
        }
    }
}
