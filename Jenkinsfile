pipeline {
    agent any

    options {
        timestamps()
        disableConcurrentBuilds()
    }

    environment {
        VENV_DIR = "${WORKSPACE}/.venv"
        PATH = "${WORKSPACE}/.venv/bin:${PATH}"
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Setup Python & Dependencies') {
            steps {
                sh '''
                    set -e
                    python3 -m venv "$VENV_DIR"
                    "$VENV_DIR/bin/python" -m pip install --upgrade pip
                    "$VENV_DIR/bin/pip" install -r requirements.txt
                '''
            }
        }

        stage('Predict Risk & Detect Flaky Tests') {
            steps {
                sh '''
                    set -e
                    python -m ml.generate_history
                    python -m ml.train
                    python -m ml.flaky
                    if git rev-parse --verify origin/main >/dev/null 2>&1; then
                        python -m ml.predict_risk --base-ref origin/main
                    else
                        python -m ml.predict_risk --base-ref HEAD~1
                    fi
                '''
            }
        }

        stage('Lint & Full Test Suite') {
            steps {
                sh '''
                    set -e
                    flake8 app tests ml perf
                    python -m pytest
                '''
            }
        }

        stage('Performance Check') {
            steps {
                sh '''
                    set -e
                    python -m perf.measure --output perf/baseline.json --iterations 200
                    python -m perf.measure --output perf/current.json --iterations 200
                    python -m perf.perf_gate --baseline perf/baseline.json --current perf/current.json
                '''
            }
        }
    }

    post {
        always {
            archiveArtifacts artifacts: 'risk_comment.md,quarantine.txt', allowEmptyArchive: true
        }
    }
}
