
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

        // --------------------------------------------------
        // 1. CHECKOUT
        // --------------------------------------------------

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

        // --------------------------------------------------
        // 2. VERIFY DOCKER
        // --------------------------------------------------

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
                        exit /b 1
                    )

                    echo Docker image verified successfully.
                '''
            }
        }

        // --------------------------------------------------
        // 3. DETERMINE TEST SUITE
        // --------------------------------------------------

        stage('Determine Test Suite') {
            steps {
                script {

                    def commitMessage = bat(
                        script: '@git log -1 --pretty=%%s',
                        returnStdout: true
                    ).trim()

                    echo "Commit Message: ${commitMessage}"

                    env.TEST_SUITE = 'all'

                    def lowerMessage = commitMessage.toLowerCase()

                    if (lowerMessage.contains('[smoke]')) {
                        env.TEST_SUITE = 'smoke'
                    }
                    else if (lowerMessage.contains('[sanity]')) {
                        env.TEST_SUITE = 'sanity'
                    }
                    else if (lowerMessage.contains('[regression]')) {
                        env.TEST_SUITE = 'regression'
                    }
                    else if (lowerMessage.contains('[all]')) {
                        env.TEST_SUITE = 'all'
                    }

                    echo "Selected Test Suite: ${env.TEST_SUITE}"
                }
            }
        }

        // --------------------------------------------------
        // 4. RUN PLAYWRIGHT API + UI TESTS
        // --------------------------------------------------

        stage('Run Playwright API UI Tests') {
            steps {
                script {

                    def markerOption = ''

                    if (env.TEST_SUITE != 'all') {
                        markerOption = "-m ${env.TEST_SUITE}"
                    }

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

    // ------------------------------------------------------
    // 5. POST-BUILD ACTIONS
    // ------------------------------------------------------

    post {

        always {

            // ----------------------------------------------
            // 5.1 PUBLISH JUNIT RESULTS
            // ----------------------------------------------

            echo 'Publishing JUnit test results...'

            junit(
                testResults: 'junit-results.xml',
                allowEmptyResults: true
            )

            // ----------------------------------------------
            // 5.2 PUBLISH ALLURE REPORT
            // ----------------------------------------------

            echo 'Publishing Allure report...'

            allure([
                results: [[path: 'allure-results']],
                includeProperties: false,
                jdk: '',
                properties: [],
                reportBuildPolicy: 'ALWAYS'
            ])

            // ----------------------------------------------
            // 5.3 ARCHIVE TEST ARTIFACTS
            // ----------------------------------------------

            archiveArtifacts(
                artifacts: 'allure-results/**, junit-results.xml',
                allowEmptyArchive: true,
                fingerprint: true
            )

            // ----------------------------------------------
            // 5.4 IDENTIFY JIRA ISSUE DYNAMICALLY
            // ----------------------------------------------

            script {

                def commitMessage = bat(
                    script: '@git log -1 --pretty=%%B',
                    returnStdout: true
                ).trim()

                echo "Commit Message for Jira: ${commitMessage}"

                def jiraIssueKey = ''

                def words = commitMessage.tokenize(' ')

                for (def word : words) {

                    def candidate = word

                    candidate = candidate.replace('[', '')
                    candidate = candidate.replace(']', '')
                    candidate = candidate.replace('(', '')
                    candidate = candidate.replace(')', '')
                    candidate = candidate.replace(',', '')
                    candidate = candidate.replace(':', '')

                    int hyphenIndex = candidate.indexOf('-')

                    if (hyphenIndex > 0 &&
                        hyphenIndex < candidate.length() - 1) {

                        String projectPart =
                            candidate.substring(0, hyphenIndex)

                        String numberPart =
                            candidate.substring(hyphenIndex + 1)

                        boolean validProject =
                            projectPart == projectPart.toUpperCase()

                        for (int i = 0; i < projectPart.length(); i++) {

                            char ch = projectPart.charAt(i)

                            if (!((ch >= 'A' && ch <= 'Z') ||
                                  (ch >= '0' && ch <= '9'))) {

                                validProject = false
                                break
                            }
                        }

                        boolean validNumber = true

                        for (int i = 0; i < numberPart.length(); i++) {

                            char ch = numberPart.charAt(i)

                            if (!(ch >= '0' && ch <= '9')) {

                                validNumber = false
                                break
                            }
                        }

                        if (validProject && validNumber) {

                            jiraIssueKey = candidate
                            break
                        }
                    }
                }

                if (jiraIssueKey) {

                    env.JIRA_ISSUE_KEY = jiraIssueKey

                    echo "Detected Jira Issue: ${env.JIRA_ISSUE_KEY}"

                } else {

                    env.JIRA_ISSUE_KEY = ''

                    echo 'No Jira issue key found in commit message.'
                }

                // ------------------------------------------
                // 5.5 POST RESULTS TO JIRA
                // ------------------------------------------

                if (
                    env.JIRA_ISSUE_KEY &&
                    fileExists('junit-results.xml') &&
                    fileExists('scripts/post_jira_results.py')
                ) {

                    echo "Posting test execution results to Jira issue ${env.JIRA_ISSUE_KEY}..."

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

                    echo 'Skipping Jira update: Jira key, JUnit report, or Jira script missing.'
                }
            }
        }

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
