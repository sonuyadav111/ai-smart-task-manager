from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
from werkzeug.security import generate_password_hash, check_password_hash
from flask_jwt_extended import (
    JWTManager,
    create_access_token,
    jwt_required,
    get_jwt_identity
)
from openai import OpenAI
import os
from dotenv import load_dotenv

# ==============================
# LOAD ENV VARIABLES
# ==============================

load_dotenv()

# ==============================
# APP CONFIG
# ==============================

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['JWT_SECRET_KEY'] = 'super-secret-key'

db = SQLAlchemy(app)
jwt = JWTManager(app)
CORS(app)

# ==============================
# OPENAI CLIENT (SECURE)
# ==============================

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# ==============================
# MODELS
# ==============================

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    email = db.Column(db.String(100), unique=True)
    password = db.Column(db.String(200))


class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200))
    description = db.Column(db.Text)
    status = db.Column(db.String(50), default="pending")
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))

# ==============================
# ROUTES
# ==============================

@app.route("/")
def home():
    return {"message": "AI Smart Task Backend Running 🚀"}

# -------- REGISTER --------
@app.route("/register", methods=["POST"])
def register():
    data = request.get_json()

    if not data.get("name") or not data.get("email") or not data.get("password"):
        return jsonify({"error": "All fields required"}), 400

    if User.query.filter_by(email=data["email"]).first():
        return jsonify({"error": "Email already exists"}), 400

    hashed_password = generate_password_hash(data["password"])

    user = User(
        name=data["name"],
        email=data["email"],
        password=hashed_password
    )

    db.session.add(user)
    db.session.commit()

    return jsonify({"message": "User registered successfully!"})


# -------- LOGIN --------
@app.route("/login", methods=["POST"])
def login():
    data = request.get_json()
    user = User.query.filter_by(email=data.get("email")).first()

    if user and check_password_hash(user.password, data.get("password")):
        access_token = create_access_token(identity=str(user.id))
        return jsonify({"access_token": access_token})
    else:
        return jsonify({"error": "Invalid credentials"}), 401


# -------- CREATE TASK --------
@app.route("/tasks", methods=["POST"])
@jwt_required()
def create_task():
    user_id = int(get_jwt_identity())
    data = request.get_json()

    if not data.get("title"):
        return jsonify({"error": "Title is required"}), 400

    task = Task(
        title=data.get("title"),
        description=data.get("description", ""),
        user_id=user_id
    )

    db.session.add(task)
    db.session.commit()

    return jsonify({"message": "Task created successfully!"})


# -------- GET TASKS --------
@app.route("/tasks", methods=["GET"])
@jwt_required()
def get_tasks():
    user_id = int(get_jwt_identity())
    tasks = Task.query.filter_by(user_id=user_id).all()

    result = []
    for task in tasks:
        result.append({
            "id": task.id,
            "title": task.title,
            "description": task.description,
            "status": task.status
        })

    return jsonify(result)


# -------- AI SUGGEST --------
@app.route("/ai-suggest", methods=["POST"])
@jwt_required()
def ai_suggest():
    data = request.get_json()
    description = data.get("description")

    if not description:
        return jsonify({"error": "Task description required"}), 400

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a productivity assistant."},
                {"role": "user", "content": f"""
Task: {description}

Return:
Priority:
Estimated Time:
Steps:
1.
2.
3.
"""}
            ],
        )

        return jsonify({
            "ai_suggestion": response.choices[0].message.content
        })

    except Exception:
        # Fallback if quota/API issue
        return jsonify({
            "ai_suggestion": f"""
Priority: High
Estimated Time: 5 hours
Steps:
1. Understand topic: {description}
2. Practice coding questions
3. Do mock interview
"""
        })


# ==============================
# RUN APP
# ==============================

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)
