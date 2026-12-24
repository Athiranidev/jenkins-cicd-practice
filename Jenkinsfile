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
        stage('Deploy') {
    steps {
        script {
            sh '''
                set -e

                DEPLOY_DIR="/var/lib/jenkins/deployments/jenkins-first-pipeline"

                # Save the currently deployed version
                cp "$DEPLOY_DIR/current/app.py" "$DEPLOY_DIR/backup/app.py"

                echo "Previous version backed up successfully."
            '''

            // Remember that a valid backup exists
            env.DEPLOYMENT_BACKUP_CREATED = 'true'

            sh '''
                set -e

                DEPLOY_DIR="/var/lib/jenkins/deployments/jenkins-first-pipeline"

                # Deploy the latest application
                cp sample-app/app.py "$DEPLOY_DIR/current/app.py"

                echo "New application deployed successfully!"
            '''
        }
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
