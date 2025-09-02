""" from flask import Flask, render_template, request, redirect, url_for, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_jwt_extended import JWTManager, jwt_required, get_jwt_identity

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///products.db'
app.config['JWT_SECRET_KEY'] = 'secretkey123'  # SAME as Auth Service

db = SQLAlchemy(app)
jwt = JWTManager(app)

# Product Model
class Product(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(80), nullable=False)
    price = db.Column(db.Float, nullable=False)
    description = db.Column(db.String(200), nullable=True)

with app.app_context():
    db.create_all()

@app.route('/')
def home():
    return redirect(url_for('products'))

# Show all products
@app.route('/products')
def products():
    all_products = Product.query.all()
    return render_template('products.html', products=all_products)

# Admin adds a product
@app.route('/add', methods=['GET', 'POST'])
@jwt_required()
def add_product():
    user = get_jwt_identity()
    # Very simple check → only allow admin
    if user['email'] != "admin@shop.com":
        return jsonify({"message": "Only admin can add products"}), 403
    
    if request.method == 'POST':
        name = request.form['name']
        price = request.form['price']
        desc = request.form['description']
        new_product = Product(name=name, price=float(price), description=desc)
        db.session.add(new_product)
        db.session.commit()
        return redirect(url_for('products'))
    
    return render_template('add_product.html')

if __name__ == '__main__':
    app.run(host="0.0.0.0",port=5003)
 """

from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({"service": "products_service", "status": "running"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5003)
