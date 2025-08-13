
# Task 4 — Flask REST API (Users)

Minimal REST API that manages user data in memory (no database).

## Endpoints

- `GET /health` — health check
- `GET /users` — list all users
- `GET /users/<id>` — get one user
- `POST /users` — create user (JSON: `name`, `email`, optional `age`, `phone`)
- `PUT /users/<id>` — update any fields
- `DELETE /users/<id>` — delete user

## Run locally (Windows PowerShell / macOS / Linux)

```bash
python -m venv .venv
# Windows PowerShell
. .venv\Scripts\Activate.ps1
# macOS/Linux
# source .venv/bin/activate

pip install -r requirements.txt
python app.py
```

The server runs at `http://127.0.0.1:5000` (Ctrl+C to stop).

## Test quickly with curl

```bash
# 1) Health
curl http://127.0.0.1:5000/health

# 2) Create
curl -X POST http://127.0.0.1:5000/users \
  -H "Content-Type: application/json" \
  -d "{\"name\": \"Asha\", \"email\": \"asha@example.com\", \"age\": 22}"

# 3) List
curl http://127.0.0.1:5000/users

# 4) Get one
curl http://127.0.0.1:5000/users/1

# 5) Update
curl -X PUT http://127.0.0.1:5000/users/1 \
  -H "Content-Type: application/json" \
  -d "{\"phone\": \"9999999999\"}"

# 6) Delete
curl -X DELETE http://127.0.0.1:5000/users/1 -i
```

## Postman

Import the provided **Task4-Flask-Users.postman_collection.json** into Postman and hit Send.
