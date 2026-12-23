
pipeline {
    agent any

    options {
        timestamps()
        skipDefaultCheckout(true)
    }

    environment {
        DOCKER_EXE = 'C:\\Users\\HI\\AppData\\Local\\Programs\\DockerDesktop\\resources\\bin\\docker.exe'
        DOCKER_IMAGE = 'playwright-automation:v1'
    }

    stages {

        stage('Checkout Source Code') {
            steps {
                echo 'Checking out latest source code from Git...'
                checkout scm
            }
        }

        stage('Verify Docker') {
            steps {
                echo 'Verifying Docker Desktop connectivity...'

                bat '''
                    @echo off
                    "%DOCKER_EXE%" --version
                    "%DOCKER_EXE%" info --format "{{.OSType}}"
                    "%DOCKER_EXE%" images
                '''
            }
        }

        stage('Run Playwright Tests') {
            steps {
                echo 'Executing Playwright tests inside Docker...'

                bat '''
                    @echo off

                    if exist allure-results rmdir /s /q allure-results
                    if exist junit-results.xml del /q junit-results.xml

                    mkdir allure-results

                    "%DOCKER_EXE%" run --rm ^
                        -v "%WORKSPACE%:/app" ^
                        -w /app ^
                        "%DOCKER_IMAGE%" ^
                        pytest test_framework_web_api.py ^
                        --browser_name chromium ^
                        --url_key Login ^
                        --headless ^
                        -v ^
                        -n 5 ^
                        --reruns 2 ^
                        --alluredir=allure-results ^
                        --junitxml=junit-results.xml
                '''
            }
        }
    }

    post {
        always {
            echo 'Publishing test results...'

            junit testResults: 'junit-results.xml',
                  allowEmptyResults: true

            archiveArtifacts artifacts: 'allure-results/**, junit-results.xml',
                             allowEmptyArchive: true
        }

        success {
            echo 'Docker Playwright pipeline completed successfully!'
        }

        failure {
            echo 'Docker Playwright pipeline failed. Check the console output.'
        }
    }
}
