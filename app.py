from flask import Flask
from flask_pymongo import PyMongo
from werkzeug.security import generate_password_hash
from routes import init_routes
import os
from flask import render_template, session,redirect

app = Flask(__name__)
app.secret_key = "supersecret"  # Change this in production

# Configure MongoDB (adjust URI if using Atlas)
app.config["MONGO_URI"] = "mongodb://localhost:27017/signature_verification"

# Initialize PyMongo
mongo = PyMongo(app)

# Default admin (hardcoded + ensured in DB)
ADMIN_USERNAME = "SAYAN"
ADMIN_PASSWORD = "sayan@123"  # change for real deployments

def ensure_admin():
    admin = mongo.db.users.find_one({"username": ADMIN_USERNAME})
    if not admin:
        mongo.db.users.insert_one({
            "username": ADMIN_USERNAME,
            "password": generate_password_hash(ADMIN_PASSWORD),
            "role": "admin"
        })
        print("Inserted default admin (username: admin)")

ensure_admin()

# Register routes
init_routes(app, mongo)

@app.route('/verify')
def verify():
    if 'username' not in session:
        return redirect('/login')
    return render_template('index.html')

if __name__ == "__main__":
    os.makedirs("uploads", exist_ok=True)
    app.run(debug=True)
