# 🚀 NEXUS TI — Sistema de Help Desk

<p align="center">
  <img src="app/static/images/logo-nexus.png" alt="NEXUS TI" width="220">
</p>

<p align="center">
  Sistema web para gerenciamento de chamados de suporte técnico.
</p>

<p align="center">
  <strong>Python · Flask · PostgreSQL · SQLAlchemy · HTML · CSS · JavaScript</strong>
</p>

---

## 📌 Sobre o projeto

O **NEXUS TI** é uma aplicação web de Help Desk desenvolvida para facilitar o gerenciamento de solicitações de suporte técnico.

O sistema permite que usuários abram chamados, acompanhem suas solicitações e consultem informações sobre cada atendimento. Também possui uma área administrativa para gerenciamento dos chamados.

O projeto foi desenvolvido com foco em boas práticas de desenvolvimento web, organização de código, autenticação de usuários, segurança e integração com banco de dados relacional.

---

## 🎬 Demonstração

<p align="center">
  <img src="assets/nexus-ti-demo.gif" alt="Demonstração do sistema NEXUS TI" width="850">
</p>

---

## ✨ Funcionalidades

- 👤 Cadastro de usuários
- 🔐 Autenticação e login
- 🚪 Logout protegido por POST e CSRF
- 🎫 Abertura de chamados de suporte
- 📝 Descrição detalhada dos problemas
- 🏷️ Categorização dos chamados
- 🚨 Definição de prioridade
- 📋 Listagem dos chamados do usuário
- 🔎 Visualização detalhada dos chamados
- 🛠️ Painel administrativo
- 🔄 Atualização do status dos chamados
- ⚡ Gerenciamento de prioridades
- 💬 Mensagens de feedback ao usuário
- 🌙 Alternância de tema
- 📱 Interface responsiva

---

## 🛠️ Tecnologias utilizadas

### Backend

- Python
- Flask
- Flask-Login
- Flask-WTF
- Flask-SQLAlchemy
- SQLAlchemy

### Banco de dados

- PostgreSQL

### Frontend

- HTML5
- CSS3
- JavaScript

### Ferramentas

- Git
- GitHub
- Visual Studio Code

---

## 🔐 Segurança

O projeto implementa recursos de segurança, incluindo:

- Autenticação de usuários
- Controle de acesso às páginas protegidas
- Proteção CSRF nos formulários
- Logout utilizando método HTTP POST
- Proteção de rotas administrativas

---

## 📂 Estrutura do projeto

```text
NEXUS-TI/
│
├── app.py
├── README.md
├── .gitignore
├── requirements.txt
│
├── assets/
│   └── nexus-ti-demo.gif
│
└── app/
    ├── __init__.py
    ├── models.py
    ├── routes.py
    │
    ├── static/
    │   ├── css/
    │   │   └── style.css
    │   ├── js/
    │   │   └── theme.js
    │   └── images/
    │       └── logo-nexus.png
    │
    └── templates/
        ├── admin.html
        ├── cadastro.html
        ├── detalhes_chamado.html
        ├── index.html
        ├── login.html
        ├── meus_chamados.html
        ├── sobre.html
        └── suporte.html
```

---

## ⚙️ Como executar o projeto localmente

### 1. Clone o repositório

```bash
git clone https://github.com/DiegoFonsca/NEXUS-TI.git
```

### 2. Entre na pasta do projeto

```bash
cd NEXUS-TI
```

### 3. Crie um ambiente virtual

```bash
python -m venv .venv
```

### 4. Ative o ambiente virtual

No Windows:

```bash
.venv\Scripts\activate
```

### 5. Instale as dependências

```bash
pip install -r requirements.txt
```

### 6. Configure o banco de dados PostgreSQL

Crie um banco de dados PostgreSQL para o projeto.

Configure as variáveis de ambiente no arquivo `.env`, localizado na raiz do projeto.

Exemplo:

```env
SECRET_KEY=sua_chave_secreta
DATABASE_URL=sua_url_de_conexao
```

> ⚠️ Não compartilhe suas credenciais nem envie o arquivo `.env` para o GitHub.

### 7. Execute a aplicação

```bash
python app.py
```

A aplicação estará disponível no endereço local configurado pelo Flask.

---

## 📚 Aprendizados e desafios

Durante o desenvolvimento deste projeto, trabalhei com:

- Estruturação de aplicações Flask
- Organização utilizando Blueprints
- Integração com PostgreSQL
- Modelagem de dados com SQLAlchemy
- Autenticação e gerenciamento de sessões
- Proteção CSRF
- Criação e validação de formulários
- Controle de acesso e permissões
- Desenvolvimento de interfaces responsivas
- Git e versionamento de código

---

## 👨‍💻 Desenvolvedor

**Diego Fonseca**

Desenvolvedor em transição de carreira para tecnologia, com foco em desenvolvimento backend utilizando Python, desenvolvimento web e construção de aplicações Full Stack.

<p>
  <a href="https://github.com/DiegoFonsca">GitHub</a> ·
  <a href="https://www.linkedin.com/in/dev-diego-fonseca/">LinkedIn</a>
</p>

---

⭐ Se gostou do projeto, deixe uma estrela no repositório!
