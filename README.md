# 🛒 Assistente Virtual de Mercearia via WhatsApp

Este projeto implementa um **Assistente Virtual** para uma mercearia, acessível via **WhatsApp**. Ele utiliza **Python**, **Flask** e **LangChain** para o processamento de linguagem natural e a lógica de conversação. A integração com o WhatsApp é feita através de um contêiner **Docker** que executa o sistema **Waha**.

O assistente é capaz de responder a perguntas sobre a mercearia utilizando um mecanismo de **Retrieval-Augmented Generation (RAG)**, que consulta as informações a partir de um arquivo `docx` fornecido.

## ✨ Funcionalidades Principais

  * **Atendimento via WhatsApp:** Permite que os clientes interajam com a mercearia através de uma interface familiar e acessível.
  * **Consulta de Informações (RAG):** Utiliza um arquivo `docx` como base de conhecimento para fornecer respostas precisas sobre produtos, horários de funcionamento, promoções, etc.
  * **Tecnologias Modernas:** Construído com **Python**, **Flask** para a API web e **LangChain** para orquestração da LLM e RAG.
  * **Implantação Simplificada:** Utiliza **Docker** e **Waha** para facilitar a configuração e o gerenciamento da integração com o WhatsApp.

## 🚀 Tecnologias Utilizadas

| Tecnologia | Descrição |
| :--- | :--- |
| **Python** | Linguagem de programação principal. |
| **Flask** | Micro-framework web para a criação da API de webhook. |
| **LangChain** | Framework para desenvolver aplicações baseadas em LLMs, orquestrando o pipeline de RAG. |
| **Waha** | Uma solução de gateway de WhatsApp para receber e enviar mensagens. |
| **Docker** | Usado para empacotar e executar o Waha e a aplicação Flask/Python. |
| **LLM (Local/Cloud)** | Modelo de Linguagem Grande (necessário configurar no LangChain). |
| **Arquivo `.docx`** | Fonte de dados para o mecanismo RAG (base de conhecimento da mercearia). |

## ⚙️ Configuração do Projeto

### Pré-requisitos

  * **Docker** e **Docker Compose** instalados.
  * **Python 3.x** e **pip** instalados (para o ambiente de desenvolvimento).

### 1\. Preparação da Base de Conhecimento

O assistente utiliza o arquivo `lista_mercearia.docx` como sua fonte de informações.

1.  Crie ou atualize o arquivo **`lista_mercearia.docx`** com todos os dados relevantes da mercearia (produtos, preços, promoções, horários, localização, etc.).
2.  Certifique-se de que o arquivo esteja na pasta **` /rag/data`**.

### 2\. Configuração do Waha

O Waha é usado para a comunicação com o WhatsApp.

1.  Configure o arquivo `docker-compose.yml` para incluir o serviço do **Waha**.
2.  Defina as variáveis de ambiente necessárias para o Waha (token de acesso, webhook URL apontando para sua aplicação Flask, etc.).

### 3\. Configuração do Ambiente Python

```bash
# Clone o repositório
git clone `** https://github.com/riconrado/botWp/ `**
cd `** botWp `**

# Crie e ative um ambiente virtual (opcional, mas recomendado)
python -m venv venv
source venv/bin/activate  # No Linux/macOS
# .\venv\Scripts\activate  # No Windows

# Instale as dependências
pip install -r requirements.txt
```

### 4\. Variáveis de Ambiente

Crie um arquivo `.env` na raiz do projeto e configure as variáveis de ambiente, incluindo:

```
# Variáveis da Aplicação Flask
FLASK_APP=app.py
FLASK_ENV=development

# Variável de chave para a LLM (exemplo: OpenAI, se aplicável)
OPENAI_API_KEY="SUA_CHAVE_AQUI"

# Porta de execução da aplicação
PORT=5000

# Nome do arquivo de conhecimento
RAG_DOC_FILE=lista_mercearia.docx
```

### 5\. Execução do Projeto

Para executar o sistema completo (Waha e aplicação Flask) com Docker Compose:

```bash
docker-compose up --build -d
```

  * O **Waha** iniciará e fornecerá um QR code para você escanear com seu celular e conectar o número do WhatsApp.
  * O **serviço Flask/Python** iniciará e estará pronto para receber as chamadas de webhook do Waha.

## 🤝 Contribuição

Contribuições são bem-vindas\! Se você encontrou um bug ou tem uma sugestão de melhoria, sinta-se à vontade para:

1.  Fazer um **Fork** do projeto.
2.  Criar uma nova **Branch** (`git checkout -b feature/minha-feature`).
3.  Fazer o **Commit** das suas alterações (`git commit -m 'Adiciona nova feature X'`).
4.  Fazer o **Push** para a Branch (`git push origin feature/minha-feature`).
5.  Abrir um **Pull Request**.
[Seu Nome/Nome da Equipe] - [@SeuHandleNoGitHub] - [seu.email@exemplo.com]

Gostaria de adicionar alguma seção específica, como detalhes sobre como o LangChain processa o arquivo `docx`?
