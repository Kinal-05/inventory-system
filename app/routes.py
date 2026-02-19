from flask import Blueprint, request, jsonify
from app import db
from app.models import Product, Order

main = Blueprint("main", __name__)

@main.route("/")
def home():
    return {"message": "Inventory System Running"}

@main.route("/products", methods=["POST"])
def add_product():
    data = request.get_json()

    product = Product(
        name=data["name"],
        description=data.get("description"),
        price=data["price"],
        quantity=data["quantity"]
    )

    db.session.add(product)
    db.session.commit()

    return jsonify(product.to_dict()), 201

@main.route("/products/<int:id>", methods=["GET"])
def get_product(id):
    product = Product.query.get(id)

    if not product:
        return {"error": "Product not found"}, 404

    return jsonify(product.to_dict())

@main.route("/products/<int:id>", methods=["PUT"])
def update_product(id):
    product = Product.query.get(id)

    if not product:
        return {"error": "Product not found"}, 404

    data = request.get_json()

    product.name = data.get("name", product.name)
    product.description = data.get("description", product.description)
    product.price = data.get("price", product.price)
    product.quantity = data.get("quantity", product.quantity)

    db.session.commit()

    return jsonify(product.to_dict())

@main.route("/products/<int:id>", methods=["DELETE"])
def delete_product(id):
    product = Product.query.get(id)

    if not product:
        return {"error": "Product not found"}, 404

    db.session.delete(product)
    db.session.commit()

    return {"message": "Product deleted successfully"}

@main.route("/orders", method=["POST"])
def create_order():
    data = request.get_json()

    #validate quantity
    quantity = data.get("quantity")
    if not quantity or quantity <= 0:
        return {"error": "Quantity must be greater than zero"}, 400

    #check product exists
    product = Product.query.get(data["product_id"])

    if not product:
        return{"error": "Product not foubd"}, 404
    
    #check stock availability
    if product.quantity < data["quantity"]:
        return {"error": "Not enough stock"}, 400
    
    #Reduce stock quantity
    product.quantity -= data["quantity"]

    #create order
    order = Order(
        product_id=product.id,
        quantity=data["quantity"]
    )

    db.session.add(order)
    db.session.commit()

    return jsonify({
        "message": "Order placed successfull", 
        "remaining_stock": product.quantity
    }), 201