pipeline {
    agent any

    environment {
        IMAGE_NAME = "myapp"
        CONTAINER_NAME = "myapp"
    }

    stages {
        stage("Build") {
            steps {
                echo "🔨 Construindo imagem Docker..."
                sh "docker build -t ${IMAGE_NAME}:latest ./app"
            }
        }

        stage("Test") {
            steps {
                echo "🧪 Executando testes unitários..."
                sh """
                    docker run --rm \
                        -w /app \
                        ${IMAGE_NAME}:latest \
                        pytest test_app.py -v
                """
            }
        }

        stage("Deploy") {
            steps {
                echo "🚀 Fazendo deploy da aplicação..."
                sh """
                    docker stop ${CONTAINER_NAME} || true
                    docker rm ${CONTAINER_NAME} || true
                    docker run -d \
                        --name ${CONTAINER_NAME} \
                        --network projeto_cicd \
                        ${IMAGE_NAME}:latest
                """
            }
        }
    }

    post {
        success {
            echo "✅ Pipeline concluído com sucesso!"
        }
        failure {
            echo "❌ Pipeline falhou. Verifique os logs acima."
        }
    }
}
