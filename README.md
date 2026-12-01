# Ambiente de Microserviços Conteinerizado

## 1. Sobre o projeto

Este projeto foi desenvolvido como atividade do Trabalho Discente Efetivo (TDE) da unidade curricular **Prática DevOps**, do curso de Análise e Desenvolvimento de Sistemas.

O objetivo é implementar um ambiente de microserviços conteinerizado, utilizando Docker e Docker Compose para integrar um servidor web, uma API e um banco de dados com persistência de informações.

A aplicação consiste em um sistema simples de cadastro e consulta de tarefas, utilizado para demonstrar a comunicação entre serviços, o isolamento de ambientes e a automação de testes.

## 2. Arquitetura da aplicação

A aplicação é composta por três serviços independentes:

| Serviço | Tecnologia | Responsabilidade |
|---|---|---|
| Servidor web | Nginx | Disponibilizar a interface e encaminhar requisições à API. |
| API | Python e FastAPI | Processar requisições e executar operações sobre as tarefas. |
| Banco de dados | PostgreSQL | Armazenar as tarefas de forma persistente. |

Os serviços são conectados por uma rede interna gerenciada pelo Docker Compose.

A persistência dos dados é implementada por meio de um volume Docker associado ao PostgreSQL, permitindo preservar os registros mesmo após a interrupção dos containers.

## 3. Tecnologias utilizadas

- **Python 3.12:** linguagem utilizada no desenvolvimento da API.
- **FastAPI:** framework para construção dos endpoints.
- **PostgreSQL 16:** banco de dados relacional.
- **Nginx:** servidor web e proxy reverso.
- **Docker:** construção e execução dos containers.
- **Docker Compose:** orquestração e comunicação entre os serviços.
- **Pytest:** execução dos testes automatizados.
- **Git e GitHub:** controle de versão e hospedagem do código.
- **GitHub Actions:** automação do processo de integração contínua.

## 4. Estrutura do projeto

```text
TDE2_DEVOPS/
│
├── api/
│   ├── app/
│   │   ├── __init__.py
│   │   └── main.py
│   │
│   ├── tests/
│   │   └── test_main.py
│   │
│   ├── requirements.txt
│   └── Dockerfile
│
├── web/
│   ├── index.html
│   └── nginx.conf
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── docker-compose.yml
├── .env.example
├── .gitignore
└── README.md
```

## 5. Pré-requisitos

Para executar o projeto, é necessário ter instalado:

- Docker Desktop;
- Git.

O Docker Desktop deve estar em execução antes de iniciar os serviços.

## 6. Configuração e execução

### 6.1. Obter o projeto

Clone o repositório:

```bash
git clone https://github.com/saravictoriaa/TDE2_DEVOPS
```

Acesse a pasta do projeto:

```bash
cd TDE2_DEVOPS
```

### 6.2. Configurar as variáveis de ambiente

Crie o arquivo `.env` a partir do modelo disponibilizado:

```powershell
Copy-Item .env.example .env
```

O arquivo contém as configurações necessárias para a conexão com o PostgreSQL.

**Observação:** as credenciais fornecidas são destinadas ao ambiente local de desenvolvimento e não devem ser utilizadas em produção.

### 6.3. Construir e iniciar os containers

Execute:

```bash
docker compose up --build -d
```

O Docker Compose será responsável por construir a imagem da API e iniciar os três serviços.

Para verificar o estado dos containers:

```bash
docker compose ps
```

### 6.4. Acessar a aplicação

Após a inicialização, os serviços estarão disponíveis em:

| Recurso | Endereço |
|---|---|
| Interface web | http://localhost:8080 |
| Documentação interativa da API | http://localhost:8000/docs |
| Verificação da API | http://localhost:8000/health |

## 7. Endpoints da API

A aplicação disponibiliza os seguintes endpoints:

| Método | Endpoint | Descrição |
|---|---|---|
| GET | `/health` | Verifica a disponibilidade da API e do banco de dados. |
| GET | `/tasks` | Consulta as tarefas cadastradas. |
| POST | `/tasks` | Cadastra uma nova tarefa. |

### Exemplo de cadastro

Requisição:

```json
{
  "title": "Estudar Docker"
}
```

A API valida o título e registra a tarefa no PostgreSQL.

## 8. Testes automatizados

Os testes são desenvolvidos com Pytest e executados dentro do container da API.

Para executar os testes localmente:

```bash
docker compose run --rm --build api python -m pytest -q
```

A suíte de testes verifica:

- Disponibilidade da API e conexão com o banco de dados;
- Cadastro e consulta de tarefas;
- Rejeição de títulos vazios;
- Rejeição de títulos com mais de 200 caracteres.

**Resultado obtido durante o desenvolvimento:** quatro testes aprovados.

## 9. Integração contínua

O projeto utiliza GitHub Actions para automatizar a validação das alterações enviadas ao repositório.

O workflow, localizado em `.github/workflows/ci.yml`, executa as seguintes etapas:

1. Obtém o código do repositório.
2. Valida a configuração do Docker Compose.
3. Constrói e inicia os containers.
4. Executa os testes automatizados com Pytest.
5. Verifica a disponibilidade da aplicação pelo Nginx.
6. Apresenta os logs em caso de falha e encerra os containers.

A automação é acionada por envios de alterações às branches configuradas e por Pull Requests direcionados à branch principal.

## 10. Encerramento dos serviços

Para interromper os containers:

```bash
docker compose down
```

Esse comando encerra e remove os containers e a rede, preservando o volume do banco de dados.

Para remover também o volume e os dados armazenados, utilize:

```bash
docker compose down -v
```

**Atenção:** o segundo comando apaga os dados persistidos no volume PostgreSQL.

## 11. Controle de versão

O projeto utiliza Git para rastreamento das alterações e GitHub para hospedagem do repositório.

O desenvolvimento é organizado por branches de funcionalidades, com integração à branch principal por meio de Pull Requests e validação automatizada pelo GitHub Actions.