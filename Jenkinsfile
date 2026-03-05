pipeline {
    agent any

    stages {

        stage('Install Dependencies') {
            steps {
                bat "C:\\Users\\syeda\\anaconda3\\python.exe -m pip install -r requirements.txt"
            }
        }

        stage('Run Tests') {
            steps {
                bat "C:\\Users\\syeda\\anaconda3\\python.exe -m pytest -v --browser=chrome --html=reports/report.html --self-contained-html"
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