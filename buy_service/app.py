""" from flask import Flask, render_template, redirect, url_for, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_jwt_extended import JWTManager, jwt_required, get_jwt_identity
import requests

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///orders.db'
app.config['JWT_SECRET_KEY'] = 'secretkey123'   # SAME as Auth Service

db = SQLAlchemy(app)
jwt = JWTManager(app)

# Order Model
class Order(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_email = db.Column(db.String(80), nullable=False)
    product_name = db.Column(db.String(80), nullable=False)
    price = db.Column(db.Float, nullable=False)

with app.app_context():
    db.create_all()

@app.route('/')
def home():
    return redirect(url_for('view_orders'))

# Checkout → Fetch cart items from Cart Service and create an order
@app.route('/checkout')
@jwt_required()
def checkout():
    user = get_jwt_identity()

    # Fetch cart items from Cart Service
    headers = {"Authorization": f"Bearer {request.headers.get('Authorization').split()[1]}"}
    try:
        resp = requests.get("http://127.0.0.1:5004/cart/api", headers=headers)
        if resp.status_code != 200:
            return jsonify({"message": "Failed to fetch cart items"}), 400
        cart_items = resp.json()
    except:
        return jsonify({"message": "Cart service not available"}), 500

    if not cart_items:
        return "Cart is empty! Add items first."

    # Create order entries
    for item in cart_items:
        order = Order(user_email=user['email'], product_name=item['name'], price=item['price'])
        db.session.add(order)
    db.session.commit()

    return redirect(url_for('view_orders'))

# View order history
@app.route('/orders')
@jwt_required()
def view_orders():
    user = get_jwt_identity()
    my_orders = Order.query.filter_by(user_email=user['email']).all()
    return render_template("orders.html", orders=my_orders, user=user)

if __name__ == '__main__':
    app.run(host="0.0.0.0",port=5005)

 """


from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({"service": "buy_service", "status": "running"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5005)
