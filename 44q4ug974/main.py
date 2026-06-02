from flask import Flask, jsonify, request
from pymongo import MongoClient
from bson.objectid import ObjectId

app = Flask(__name__)
client = MongoClient('mongodb+srv://vu241fa04c84_db_user:8978787959@cluster0.rqphorj.mongodb.net/?appName=Cluster0')
db = client["ecommerce-db"]
products_collection = db["products"]
print("DB connected")
@app.route('/')
def home():
    return "hello welcome to ecommerces.Db connected"

@app.route('/products', methods=["POST"])
def add_product():
    data = request.get_json()

    product = {
        "name": data.get("name"),
        "price": data.get("price"),
        "category": data.get("category"),
        "stock": data.get("stock"),
        "brand": data.get("brand"),
        "rating": data.get("rating")
        
    }

    products_collection.insert_one(product)

    return jsonify({"message": "Product Added Successfully"})
@app.route('/products', methods=["GET"])
def get_products():

    products = []

    for product in products_collection.find():

        product["_id"] = str(product["_id"])
        products.append(product)

    return jsonify(products)
@app.route('/products/<id>', methods=["DELETE"])
def delete_product(id):

    products_collection.delete_one({"_id": ObjectId(id)})

    return jsonify({"message": "Product Deleted Successfully"})
@app.route('/products/<id>', methods=["PUT"])
def update_product(id):

    data = request.get_json()

    updated_product = {
        "name": data.get("name"),
        "price": data.get("price"),
        "category": data.get("category"),
        "stock": data.get("stock"),
        "brand": data.get("brand"),
        "rating": data.get("rating")
    }

    products_collection.update_one(
        {"_id": ObjectId(id)},
        {"$set": updated_product}
    )

    return jsonify({"message": "Product Updated Successfully"})

if __name__ == "__main__":
    app.run(debug=True)
