
pipeline {
    agent any

    stages {

        stage('Install Python Dependencies') {
            steps {
                bat '''
                    if not exist .venv (
                        python -m venv .venv
                    )

                    .venv\\Scripts\\python.exe -m pip install -r requirements.txt
                '''
            }
        }

        stage('Run API Regression Tests') {
            steps {
                bat '''
                    if not exist reports mkdir reports

                    .venv\\Scripts\\python.exe -m pytest tests\\api -m regression -v -s --junitxml=reports\\jenkins-results.xml --alluredir=reports\\allure-results --clean-alluredir

                    if errorlevel 1 exit /b 1
                '''
            }
        }
    }

    post {
        always {
            junit allowEmptyResults: true,
                  testResults: 'reports/jenkins-results.xml'

            allure([
                includeProperties: false,
                jdk: '',
                reportBuildPolicy: 'ALWAYS',
                results: [[path: 'reports/allure-results']]
            ])
        }
    }
}
