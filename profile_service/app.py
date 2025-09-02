""" from flask import Flask, render_template, request, jsonify
from flask_jwt_extended import JWTManager, jwt_required, get_jwt_identity

app = Flask(__name__)
app.config['JWT_SECRET_KEY'] = 'secretkey123'   # Must be SAME as Auth Service

jwt = JWTManager(app)

@app.route('/')
def home():
    return "Profile Service Running!"

@app.route('/profile', methods=['POST'])
@jwt_required()
def profile():
    '''
    Expecting JWT token in Authorization header
    Example:
        curl -X POST http://127.0.0.1:5002/profile -H "Authorization: Bearer <token>"
    '''
    user = get_jwt_identity()
    return render_template("profile.html", user=user)

if __name__ == '__main__':
    app.run(host="0.0.0.0",port=5002)
 """

from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({"service": "profile_service", "status": "running"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5002)
