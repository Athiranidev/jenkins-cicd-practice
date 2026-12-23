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
     
    }
}