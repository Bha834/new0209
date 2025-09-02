""" from flask import Flask, render_template, request, redirect, url_for, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_jwt_extended import JWTManager, jwt_required, get_jwt_identity

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///cart.db'
app.config['JWT_SECRET_KEY'] = 'secretkey123'   # SAME as Auth Service

db = SQLAlchemy(app)
jwt = JWTManager(app)

# Cart Model
class Cart(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_email = db.Column(db.String(80), nullable=False)
    product_name = db.Column(db.String(80), nullable=False)
    price = db.Column(db.Float, nullable=False)

with app.app_context():
    db.create_all()

@app.route('/')
def home():
    return redirect(url_for('view_cart'))

# View user cart
@app.route('/cart')
@jwt_required()
def view_cart():
    user = get_jwt_identity()
    items = Cart.query.filter_by(user_email=user['email']).all()
    return render_template("cart.html", items=items, user=user)

# Add product to cart
@app.route('/cart/add', methods=['GET', 'POST'])
@jwt_required()
def add_to_cart():
    user = get_jwt_identity()
    
    if request.method == 'POST':
        name = request.form['name']
        price = float(request.form['price'])
        item = Cart(user_email=user['email'], product_name=name, price=price)
        db.session.add(item)
        db.session.commit()
        return redirect(url_for('view_cart'))
    
    return render_template("add_to_cart.html")

# API to fetch cart data
@app.route('/cart/api')
@jwt_required()
def cart_api():
    user = get_jwt_identity()
    items = Cart.query.filter_by(user_email=user['email']).all()
    return jsonify([{"name": i.product_name, "price": i.price} for i in items])

if __name__ == '__main__':
    app.run(host="0.0.0.0",port=5004)

 """

from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({"service": "cart_service", "status": "running"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5004)
