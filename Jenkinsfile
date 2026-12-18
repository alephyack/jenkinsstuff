pipeline {
    agent any

    stages {
        stage('Hello') {
            steps {
                echo 'Hello World with git and python and gitjenkins'
                git branch: 'main', credentialsId: 'c5a45e20-b7a2-49aa-83c3-d870be3ba587', url: 'git@github.com:alephyack/jenkinsstuff.git'
                sh 'cat file.txt'
                sh 'python3 main.py'
            }
        }
    }
}
