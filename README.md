# Python Django API

API RESTful construída com Django e Django REST Framework.

## Instalação

```bash
python -m venv venv
source venv/bin/activate  # No Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Configuração

```bash
python manage.py migrate
```

## Desenvolvimento

```bash
python manage.py runserver 3001
```

## Produção

```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:3001 config.wsgi:application
```

## Endpoints

- `GET /` - Mensagem de boas-vindas
- `GET /health` - Health check da API
- `GET /admin` - Painel administrativo do Django
