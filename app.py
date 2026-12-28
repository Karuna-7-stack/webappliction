
from flask import Flask, render_template_string, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "online-shopping-demo-key"

# Product details and product images
products = [
    {
        "id": 1,
        "name": "Laptop",
        "price": 45000,
        "image": "https://images.unsplash.com/photo-1496181133206-80ce9b88a853?w=500"
    },
    {
        "id": 2,
        "name": "Headphones",
        "price": 2500,
        "image": "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=500"
    },
    {
        "id": 3,
        "name": "Smart Watch",
        "price": 3500,
        "image": "https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=500"
    },
    {
        "id": 4,
        "name": "Camera",
        "price": 30000,
        "image": "https://images.unsplash.com/photo-1516035069371-29a1b244cc32?w=500"
    },
    {
        "id": 5,
        "name": "Mobile Phone",
        "price": 20000,
        "image": "https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?w=500"
    },
    {
        "id": 6,
        "name": "Shoes",
        "price": 1800,
        "image": "https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=500"
    }
]

# HTML template for the shopping application
page = """
<!DOCTYPE html>
<html>
<head>
    <title>Online Shopping Store</title>
    <meta name="viewport" content="width=device-width, initial-scale=1">

    <style>
        body {
            font-family: Arial, sans-serif;
            margin: 0;
            background: #f4f4f4;
        }

        header {
            background: #172b4d;
            color: white;
            padding: 20px;
            text-align: center;
        }

        nav {
            background: #243b63;
            padding: 12px;
            text-align: right;
        }

        nav a {
            color: white;
            text-decoration: none;
            margin-right: 25px;
            font-weight: bold;
        }

        h2 {
            text-align: center;
            color: #172b4d;
        }

        .products {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(230px, 1fr));
            gap: 22px;
            padding: 25px;
        }

        .card {
            background: white;
            border-radius: 10px;
            padding: 15px;
            text-align: center;
            box-shadow: 0 3px 8px #cccccc;
        }

        .card img {
            width: 100%;
            height: 180px;
            object-fit: cover;
            border-radius: 8px;
        }

        .price {
            color: #087a43;
            font-size: 20px;
            font-weight: bold;
        }

        button {
            background: #172b4d;
            color: white;
            padding: 10px 18px;
            border: none;
            border-radius: 5px;
            cursor: pointer;
        }

        button:hover {
            background: #087a43;
        }

        .cart {
            background: white;
            margin: 25px auto;
            padding: 20px;
            max-width: 750px;
            border-radius: 10px;
        }

        .cart-item {
            border-bottom: 1px solid #ddd;
            padding: 12px;
        }

        .message {
            text-align: center;
            color: green;
            font-weight: bold;
            padding: 15px;
        }

        footer {
            background: #172b4d;
            color: white;
            text-align: center;
            padding: 15px;
            margin-top: 30px;
        }
    </style>
</head>

<body>

<header>
    <h1>ONLINE SHOPPING STORE</h1>
    <p>Everything you need, in one place!</p>
</header>

<nav>
    <a href="/">Home</a>
    <a href="/cart">My Cart ({{ cart_count }})</a>
</nav>

{% if message %}
    <div class="message">{{ message }}</div>
{% endif %}

{% if page_type == 'home' %}

<h2>Our Products</h2>

<div class="products">
    {% for product in products %}
    <div class="card">
        <img src="{{ product.image }}"
             alt="{{ product.name }}"
             onerror="this.src='https://placehold.co/400x250?text=Product+Image'">

        <h3>{{ product.name }}</h3>
        <p class="price">₹{{ product.price }}</p>

        <form action="/add/{{ product.id }}" method="POST">
            <button type="submit">Add to Cart</button>
        </form>
    </div>
    {% endfor %}
</div>

{% elif page_type == 'cart' %}

<div class="cart">
    <h2>My Shopping Cart</h2>

    {% if cart_items %}
        {% for item in cart_items %}
        <div class="cart-item">
            <h3>{{ item.name }}</h3>
            <p>Price: ₹{{ item.price }}</p>
            <p>Quantity: {{ item.quantity }}</p>
            <p>Subtotal: ₹{{ item.subtotal }}</p>

            <a href="/remove/{{ item.id }}">Remove</a>
        </div>
        {% endfor %}

        <h2>Total Amount: ₹{{ total }}</h2>

        <form action="/checkout" method="POST">
            <button type="submit">Proceed to Checkout</button>
        </form>
    {% else %}
        <p>Your shopping cart is empty.</p>
    {% endif %}
</div>

{% elif page_type == 'success' %}

<div class="cart">
    <h2>Order Placed Successfully!</h2>
    <p class="message">Thank you for shopping with us.</p>
    <p>Your order total is ₹{{ total }}.</p>
    <p>This is a demonstration checkout. No real payment was made.</p>
</div>

{% endif %}

<footer>
    <p>Online Shopping Store | Cloud Computing Lab</p>
</footer>

</body>
</html>
"""


# Display all products
@app.route("/")
def home():
    cart = session.get("cart", {})
    cart_count = sum(cart.values())

    return render_template_string(
        page,
        products=products,
        cart_count=cart_count,
        page_type="home",
        message=""
    )


# Add a product to the cart
@app.route("/add/<int:product_id>", methods=["POST"])
def add_to_cart(product_id):
    if not any(p["id"] == product_id for p in products):
        return "Product not found", 404

    cart = session.get("cart", {})
    key = str(product_id)
    cart[key] = cart.get(key, 0) + 1
    session["cart"] = cart

    return redirect(url_for("home"))


# Display shopping cart
@app.route("/cart")
def view_cart():
    cart = session.get("cart", {})
    cart_items = []
    total = 0

    for product in products:
        quantity = cart.get(str(product["id"]), 0)

        if quantity > 0:
            subtotal = product["price"] * quantity

            cart_items.append({
                "id": product["id"],
                "name": product["name"],
                "price": product["price"],
                "quantity": quantity,
                "subtotal": subtotal
            })

            total += subtotal

    cart_count = sum(cart.values())

    return render_template_string(
        page,
        cart_items=cart_items,
        total=total,
        cart_count=cart_count,
        page_type="cart",
        message=""
    )


# Remove a product from the cart
@app.route("/remove/<int:product_id>")
def remove_from_cart(product_id):
    cart = session.get("cart", {})
    cart.pop(str(product_id), None)
    session["cart"] = cart

    return redirect(url_for("view_cart"))


# Checkout demonstration
@app.route("/checkout", methods=["POST"])
def checkout():
    cart = session.get("cart", {})
    total = sum(
        p["price"] * cart.get(str(p["id"]), 0)
        for p in products
    )

    if not cart:
        return redirect(url_for("view_cart"))

    session["cart"] = {}

    return render_template_string(
        page,
        total=total,
        cart_count=0,
        page_type="success",
        message=""
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
