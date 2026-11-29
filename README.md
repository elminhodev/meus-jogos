# 🎮 Meus Jogos - API com Django

API REST simples para gerenciar um backlog de jogos, com uma página que consome a API usando `fetch`.

Trabalho final de Programação para Internet - UENP, Campus Luiz Meneghel.

## 🚀 Como rodar

1. `python -m venv venv`
2. `venv\Scripts\activate`
3. `pip install -r requirements.txt`
4. `python manage.py migrate`
5. `python manage.py runserver`

Acesse: http://127.0.0.1:8000/

## 🔐 Admin

- Usuário: `admin`
- Senha: `123`

Acesse em: http://127.0.0.1:8000/admin/

## 🗄️ Banco de dados

Usei o arquivo `db.sqlite3`, já com 3 jogos cadastrados.

## 📡 Rotas da API

| Método | URL | Descrição | Respostas |
|--------|------------------|------------------|---------------|
| GET | /api/jogos/ | Lista os jogos | 200 |
| POST | /api/jogos/ | Cadastra um jogo | 201, 400 |
| GET | /api/jogos/`<id>`/ | Busca um jogo | 200, 404 |
| PUT | /api/jogos/`<id>`/ | Altera um jogo | 200, 400, 404 |
| DELETE | /api/jogos/`<id>`/ | Exclui um jogo | 204, 404 |

## 🧩 Model `Jogo`

| Campo | Tipo |
|------------|----------|
| titulo | texto |
| plataforma | texto |
| nota | número |
| zerado | booleano |
