
from flask import Flask, request, jsonify

app = Flask(__name__)

# In-memory "database"
users = []
next_id = 1

def find_user(user_id):
    return next((u for u in users if u["id"] == user_id), None)

@app.get("/health")
def health():
    return jsonify(status="ok"), 200

@app.get("/users")
def list_users():
    return jsonify(users), 200

@app.get("/users/<int:user_id>")
def get_user(user_id):
    user = find_user(user_id)
    if not user:
        return jsonify(error="User not found"), 404
    return jsonify(user), 200

@app.post("/users")
def create_user():
    global next_id
    data = request.get_json(silent=True)
    if not data:
        return jsonify(error="Request must be JSON"), 400

    # Basic validation
    name = data.get("name")
    email = data.get("email")
    if not name or not email:
        return jsonify(error="Fields 'name' and 'email' are required"), 400

    user = {
        "id": next_id,
        "name": name,
        "email": email,
        "age": data.get("age"),
        "phone": data.get("phone"),
    }
    next_id += 1
    users.append(user)
    return jsonify(user), 201

@app.put("/users/<int:user_id>")
def update_user(user_id):
    data = request.get_json(silent=True)
    if not data:
        return jsonify(error="Request must be JSON"), 400

    user = find_user(user_id)
    if not user:
        return jsonify(error="User not found"), 404

    for field in ("name", "email", "age", "phone"):
        if field in data:
            user[field] = data[field]
    return jsonify(user), 200

@app.delete("/users/<int:user_id>")
def delete_user(user_id):
    user = find_user(user_id)
    if not user:
        return jsonify(error="User not found"), 404
    users.remove(user)
    return ("", 204)

if __name__ == "__main__":
    # Debug True for development; don't use in production
    app.run(debug=True)
