pipeline {
    agent any

    // 1. ISSO AQUI DIZ AO JENKINS PARA USAR O EXECUTÁVEL DO DOCKER INSTALADO PELO PLUGIN
    tools {
        dockerTool 'default' 
    }

    environment {
        IMAGE_NAME = "myapp"
        CONTAINER_NAME = "myapp"
    }

    stages {
        stage("Build") {
            steps {
                echo "🔨 Construindo imagem Docker..."
                script {
                    appImage = docker.build("${IMAGE_NAME}:latest", "./app")
                }
            }
        }

        stage("Test") {
            steps {
                echo "🧪 Executando testes unitários..."
                script {
                    appImage.inside("-w /app") {
                        sh "pytest test_app.py -v"
                    }
                }
            }
        }

        stage("Deploy") {
            steps {
                echo "🚀 Fazendo deploy da aplicação..."
                script {
                    sh "docker stop ${CONTAINER_NAME} || true"
                    sh "docker rm ${CONTAINER_NAME} || true"
                    
                    // 2. CORREÇÃO DA REDE: Ajustado de 'projeto_cicd' para 'cicd' (que é o nome definido no seu docker-compose)
                    appImage.run("--name ${CONTAINER_NAME} --network cicd")
                }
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
