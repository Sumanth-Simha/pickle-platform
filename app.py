from flask import Flask, request, jsonify, render_template
from pymongo import MongoClient
from flask_cors import CORS
import datetime
import bcrypt

app = Flask(__name__)
CORS(app)

# -----------------------------
# MongoDB Connection
# -----------------------------

client = MongoClient("mongodb://localhost:27017")
db = client["pickle_platform"]

products = db["products"]
orders = db["orders"]
users = db["users"]
behavior = db["user_behavior"]

# -----------------------------
# Frontend Page Routes
# -----------------------------

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/products_page")
def products_page():
    return render_template("products.html")

@app.route("/inventory_page")
def inventory_page():
    return render_template("inventory.html")

@app.route("/recommend_page")
def recommend_page():
    return render_template("recommendations.html")

@app.route("/login_page")
def login_page():
    return render_template("login.html")

@app.route("/signup_page")
def signup_page():
    return render_template("signup.html")


# ----------------------------------
# API 1: Get all products
# ----------------------------------

@app.route("/products", methods=["GET"])
def get_products():

    product_list = list(products.find({}, {"_id": 0}))

    return jsonify(product_list)


# ----------------------------------
# API 2: Place order
# ----------------------------------

@app.route("/order", methods=["POST"])
def place_order():

    data = request.json

    if not data:
        return jsonify({"message": "Invalid request"}), 400

    user_id = data.get("user_id")
    product_id = data.get("product_id")
    quantity = int(data.get("quantity", 1))

    product = products.find_one({"product_id": product_id})

    if not product:
        return jsonify({"message": "Product not found"}), 404

    if product["stock"] < quantity:
        return jsonify({"message": "Out of stock"}), 400

    total_price = product["price"] * quantity

    order = {
        "order_id": "o" + str(orders.count_documents({}) + 1),
        "user_id": user_id,
        "product_id": product_id,
        "quantity": quantity,
        "total_price": total_price,
        "status": "confirmed",
        "timestamp": str(datetime.datetime.now())
    }

    orders.insert_one(order)

    # Update stock
    products.update_one(
        {"product_id": product_id},
        {"$inc": {"stock": -quantity}}
    )

    return jsonify({
        "message": "Order placed successfully",
        "order": order
    })


# ----------------------------------
# API 3: View all orders
# ----------------------------------

@app.route("/orders", methods=["GET"])
def get_orders():

    order_list = list(orders.find({}, {"_id": 0}))

    return jsonify(order_list)


# ----------------------------------
# API 4: Recommendations
# ----------------------------------

@app.route("/recommend/<user_id>", methods=["GET"])
def recommend(user_id):

    user_data = behavior.find_one({"user_id": user_id})

    if not user_data:
        return jsonify({"message": "No behavior data found"})

    purchased = user_data.get("purchased_products", [])

    if "p101" in purchased:
        recs = list(products.find({"category": "Pickles"}, {"_id": 0}))
    else:
        recs = list(products.find({"category": "Snacks"}, {"_id": 0}))

    return jsonify(recs)


# ----------------------------------
# API 5: Inventory Dashboard
# ----------------------------------

@app.route("/inventory", methods=["GET"])
def inventory():

    product_list = list(products.find({}, {"_id": 0}))

    return jsonify({
        "inventory": product_list
    })


# ----------------------------------
# API 6: User Signup
# ----------------------------------

@app.route("/signup", methods=["POST"])
def signup():

    data = request.json

    name = data.get("name")
    email = data.get("email")
    password = data.get("password")

    existing_user = users.find_one({"email": email})

    if existing_user:
        return jsonify({"message": "User already exists"}), 400

    hashed_password = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt())

    user = {
        "user_id": "u" + str(users.count_documents({}) + 1),
        "name": name,
        "email": email,
        "password": hashed_password.decode("utf-8"),
        "created_at": str(datetime.datetime.now())
    }

    users.insert_one(user)

    return jsonify({
        "message": "User created successfully",
        "user_id": user["user_id"]
    })


# ----------------------------------
# API 7: Login
# ----------------------------------

@app.route("/login", methods=["POST"])
def login():

    data = request.json

    email = data.get("email")
    password = data.get("password")

    user = users.find_one({"email": email})

    if not user:
        return jsonify({"message": "User not found"}), 404

    if bcrypt.checkpw(password.encode("utf-8"), user["password"].encode("utf-8")):

        return jsonify({
            "message": "Login successful",
            "user_id": user["user_id"],
            "name": user["name"]
        })

    else:
        return jsonify({"message": "Invalid password"}), 401


# ----------------------------------
# API 8: User Profile
# ----------------------------------

@app.route("/profile/<user_id>", methods=["GET"])
def profile(user_id):

    user = users.find_one({"user_id": user_id}, {"_id": 0, "password": 0})

    if not user:
        return jsonify({"message": "User not found"}), 404

    return jsonify(user)


# ----------------------------------
# Run Server
# ----------------------------------

if __name__ == "__main__":
    app.run(debug=True)