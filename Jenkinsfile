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
         stage('Docker Build') {
            steps {
                echo 'Building Docker image...'
                sh 'docker build -t jenkins-python-app:v${BUILD_NUMBER} .'
            }
        }

        stage('Docker Test') {
        steps {
            echo 'Testing Docker container...'
            sh '''
                output=$(docker run --rm jenkins-python-app:v${BUILD_NUMBER})
                echo "$output"
                echo "$output" | grep -q "Result: 30"
            '''
        }
    }
            stage('Deploy') {
            steps {
                script {
                    def deployDir = '/var/lib/jenkins/deployments/jenkins-first-pipeline'
                    def backupCreated = false

                    try {
                        // Step 1: Back up the current version
                        sh """
                            set -e
                            cp '${deployDir}/current/app.py' '${deployDir}/backup/app.py'
                            echo "Previous version backed up successfully."
                        """

                        backupCreated = true

                        // Step 2: Deploy the latest version
                        sh """
                            set -e
                            cp sample-app/app.py '${deployDir}/current/app.py'
                            echo "New version deployed."
                        """

                        // Step 3: Verify deployment
                        sh """
                            set -e
                            test -s '${deployDir}/current/app.py'
                            echo "Deployment verification passed."
                        """

                    } catch (Exception err) {

                        if (backupCreated) {
                            echo "Deployment failed! Starting rollback."

                            sh """
                                set -e
                                cp '${deployDir}/backup/app.py' '${deployDir}/current/app.py'
                                echo "Rollback completed. Previous version restored."
                            """

                        } else {
                            echo "Backup creation failed. No rollback possible."
                        }

                        throw err
                    }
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
