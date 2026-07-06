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
                script {
                    // O plugin assume o diretório atual, então passamos o caminho "./app"
                    // e salvamos a referência da imagem na variável 'appImage'
                    appImage = docker.build("${IMAGE_NAME}:latest", "./app")
                }
            }
        }

        stage("Test") {
            steps {
                echo "🧪 Executando testes unitários..."
                script {
                    // O método .inside() cria o container, entra nele, executa o comando e depois o destrói (--rm automático)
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
                    // Remove o container antigo se ele já estiver rodando
                    sh "docker stop ${CONTAINER_NAME} || true"
                    sh "docker rm ${CONTAINER_NAME} || true"
                    
                    // Roda a imagem como um container em background (-d)
                    appImage.run("--name ${CONTAINER_NAME} --network projeto_cicd")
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
