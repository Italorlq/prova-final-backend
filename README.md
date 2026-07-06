# API de Agendamento - Lava Jato 🚗🚿

Projeto desenvolvido como requisito para a Prova Final de Lab de Programação Back-End. A aplicação gerencia o catálogo de serviços de um lava jato e os agendamentos dos clientes.

## 👨‍💻 Autor
Italo Silva Coutinho

## 🛠️ Tecnologias Utilizadas
* Python 3.11
* Django & Django REST Framework
* Banco de Dados: SQLite
* Docker

## 🚀 Como executar o projeto via Docker

A aplicação está conteinerizada e publicada no Docker Hub. Para rodar a API em qualquer máquina, basta executar o comando abaixo no seu terminal:

\`\`\`bash
docker run -p 8000:8000 italorlq/lava_jato_api
\`\`\`

Após o servidor iniciar, acesse no navegador: 
👉 [http://localhost:8000/api/](http://localhost:8000/api/)