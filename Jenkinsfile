
pipeline {
    agent any

    options {
        timestamps()
        disableConcurrentBuilds()
        skipDefaultCheckout(true)
    }

    environment {
        DOCKER_EXE = 'C:\\Users\\HI\\AppData\\Local\\Programs\\DockerDesktop\\resources\\bin\\docker.exe'
        DOCKER_IMAGE = 'playwright-automation:v1'
        JIRA_BASE_URL = 'https://azharullamohammed2.atlassian.net'
    }

    stages {

        // ================================================
        // 1. CHECKOUT SOURCE CODE
        // ================================================

        stage('Checkout') {
            steps {
                echo 'Checking out latest Playwright API + UI source code...'

                checkout scm

                bat '''
                    @echo off
                    echo Current Git branch:
                    git branch --show-current

                    echo Latest commit:
                    git log -1 --oneline
                '''
            }
        }

        // ================================================
        // 2. VERIFY DOCKER
        // ================================================

        stage('Verify Docker') {
            steps {
                echo 'Verifying Docker Desktop and automation image...'

                bat '''
                    @echo off

                    "%DOCKER_EXE%" --version

                    "%DOCKER_EXE%" info --format "{{.OSType}}"

                    "%DOCKER_EXE%" image inspect "%DOCKER_IMAGE%" >nul

                    if errorlevel 1 (
                        echo ERROR: Docker image %DOCKER_IMAGE% not found.
                        exit /b 1)

                    echo Docker image verified successfully.
                '''
            }
        }

        // ================================================
        // 3. DETERMINE TEST SUITE
        // ================================================

        stage('Determine Test Suite') {
            steps {
                script {
                    def commitMessage = bat(script: '@git log -1 --pretty=%%s',returnStdout: true).trim()

                    echo "Commit Message: ${commitMessage}"

                    // Default test suite
                    env.TEST_SUITE = 'all'

                    // Identify requested suite from commit message

                    def suiteMatch = commitMessage.find(/(?i)\[(smoke|sanity|regression|all)\]/)

                    if (suiteMatch) {
                        env.TEST_SUITE = suiteMatch
                            .replace('[', '')
                            .replace(']', '')
                            .toLowerCase()
                    }

                    echo "Selected Test Suite: ${env.TEST_SUITE}"
                }
            }
        }

        // ================================================
        // 4. RUN PLAYWRIGHT API + UI TESTS IN DOCKER
        // ================================================

        stage('Run Playwright API UI Tests') {
            steps {
                script {
                    def markerOption = ''

                    if (env.TEST_SUITE != 'all') {markerOption = "-m ${env.TEST_SUITE}"}

                    echo "Executing ${env.TEST_SUITE} test suite inside Docker..."

                    bat """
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
                            ${markerOption} ^
                            --alluredir=allure-results ^
                            --junitxml=junit-results.xml

                        if errorlevel 1 exit /b 1
                    """
                }
            }
        }
    }

    // ================================================
    // 5. POST BUILD ACTIONS
    // ================================================

    post {

        always {

            // --------------------------------------------
            // 5.1 Publish JUnit results
            // --------------------------------------------

            echo 'Publishing JUnit test results...'

            junit(testResults: 'junit-results.xml',allowEmptyResults: true)

            // --------------------------------------------
            // 5.2 Publish Allure report
            // --------------------------------------------

            echo 'Publishing Allure report...'

            allure([
                results: [[path: 'allure-results']],
                includeProperties: false,
                jdk: '',
                properties: [],
                reportBuildPolicy: 'ALWAYS'])

            // --------------------------------------------
            // 5.3 Archive test execution artifacts
            // --------------------------------------------

            archiveArtifacts(
                artifacts: 'allure-results/**, junit-results.xml',
                allowEmptyArchive: true,
                fingerprint: true)

            // --------------------------------------------
            // 5.4 Identify Jira issue dynamically
            // --------------------------------------------

            script {

                def commitMessage = bat(
                    script: '@git log -1 --pretty=%%B',
                    returnStdout: true).trim()

                echo "Commit Message for Jira: ${commitMessage}"

                // Extract Jira issue key as a String (no Matcher object retained)
                def jiraIssueKey = commitMessage.find(
                    /\b[A-Z][A-Z0-9]*-\d+\b/)

                if (jiraIssueKey) {

                    env.JIRA_ISSUE_KEY = jiraIssueKey.toUpperCase()

                    echo "Detected Jira Issue: ${env.JIRA_ISSUE_KEY}"

                } else {

                    env.JIRA_ISSUE_KEY = ''

                    echo 'No Jira issue key found in commit message.'
                }

                // ----------------------------------------
                // 5.5 Post test results to Jira
                // ----------------------------------------

                if (
                    env.JIRA_ISSUE_KEY &&
                    fileExists('junit-results.xml') &&
                    fileExists('scripts/post_jira_results.py')
                ) {

                    echo "Posting test execution results to Jira: ${env.JIRA_ISSUE_KEY}..."

                    withCredentials([
                        usernamePassword(
                            credentialsId: 'jira-api-creds',
                            usernameVariable: 'JIRA_EMAIL',
                            passwordVariable: 'JIRA_API_TOKEN'
                        )
                    ]) {

                        withEnv([
                            "PIPELINE_RESULT=${currentBuild.currentResult ?: 'UNKNOWN'}",
                            "JIRA_ISSUE_KEY=${env.JIRA_ISSUE_KEY}",
                            "JIRA_BASE_URL=${JIRA_BASE_URL}"
                        ]) {

                            bat '''
                                @echo off

                                "%DOCKER_EXE%" run --rm ^
                                    -v "%WORKSPACE%:/app" ^
                                    -w /app ^
                                    -e JIRA_EMAIL ^
                                    -e JIRA_API_TOKEN ^
                                    -e BUILD_URL ^
                                    -e BUILD_NUMBER ^
                                    -e PIPELINE_RESULT ^
                                    -e JIRA_ISSUE_KEY ^
                                    -e JIRA_BASE_URL ^
                                    "%DOCKER_IMAGE%" ^
                                    python scripts/post_jira_results.py
                            '''
                        }
                    }

                } else {

                    echo 'Skipping Jira comment: Jira key, JUnit report, or Jira script missing.'
                }
            }
        }

        // ================================================
        // 6. FINAL BUILD STATUS
        // ================================================

        success {
            echo 'Docker Playwright pipeline completed successfully!'
        }

        failure {
            echo 'Docker Playwright pipeline failed. Check Jenkins console output.'
        }

        aborted {
            echo 'Docker Playwright pipeline was aborted.'
        }
    }
}
