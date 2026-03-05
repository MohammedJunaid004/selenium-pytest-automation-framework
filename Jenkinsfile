pipeline {
    agent any

    stages {

        stage('Install Dependencies') {
            steps {
                bat "python -m pip install -r requirements.txt"
            }
        }

        stage('Run Tests') {
            steps {
                bat "python -m pytest -v --browser=chrome --html=reports/report.html --self-contained-html"
            }
        }

    }

    post {
        always {
            publishHTML(target: [
                reportDir: 'reports',
                reportFiles: 'report.html',
                reportName: 'Automation Test Report'
            ])
        }
    }
}