from flask import Flask, render_template_string, request, redirect, session

app = Flask(__name__)
app.secret_key = "hoopkicks_secret_key"

users = {
    "admin": {"password": "admin123", "role": "admin"}
}

products = [
    {"id": 1, "name": "Nike KD18 Warning Label", "brand": "Nike", "price": 8095, "stock": 12, "tag": "Elite Scorer"},
    {"id": 2, "name": "Nike Sabrina 3 What The?", "brand": "Nike", "price": 8095, "stock": 10, "tag": "Quick Guard"},
    {"id": 3, "name": "Nike Book 2 Spiridon", "brand": "Nike", "price": 7495, "stock": 9, "tag": "Smooth Shooter"},
    {"id": 4, "name": "Nike G.T. Cut Academy 2 EP", "brand": "Nike", "price": 4995, "stock": 15, "tag": "Fast Footwork"},
    {"id": 5, "name": "Nike Ja 3", "brand": "Nike", "price": 6895, "stock": 8, "tag": "Explosive Guard"},
    {"id": 6, "name": "Nike LeBron 23", "brand": "Nike", "price": 9995, "stock": 6, "tag": "Power Forward"},
    {"id": 7, "name": "Adidas Harden Vol. 10", "brand": "Adidas", "price": 8995, "stock": 7, "tag": "Court Control"},
    {"id": 8, "name": "Adidas Anthony Edwards 2", "brand": "Adidas", "price": 7995, "stock": 11, "tag": "Rising Star"},
    {"id": 9, "name": "Puma MB.04", "brand": "Puma", "price": 8495, "stock": 9, "tag": "Flashy Handles"},
    {"id": 10, "name": "Puma All-Pro Nitro", "brand": "Puma", "price": 6995, "stock": 13, "tag": "All-Around"},
    {"id": 11, "name": "Under Armour Curry 12", "brand": "Under Armour", "price": 8995, "stock": 7, "tag": "Sharp Shooter"},
    {"id": 12, "name": "New Balance Two Wxy V6", "brand": "New Balance", "price": 7595, "stock": 10, "tag": "Two-Way Player"},
]

orders = []

style = """
<style>
* {
    box-sizing: border-box;
}

body {
    margin: 0;
    font-family: 'Segoe UI', Arial, sans-serif;
    background: #0f0f0f;
    color: white;
}

header {
    background: linear-gradient(135deg, #ff4d00, #ffb703);
    padding: 28px;
    text-align: center;
}

header h1 {
    margin: 0;
    font-size: 42px;
}

header p {
    margin: 8px 0 0;
    font-size: 16px;
}

nav {
    background: #050505;
    padding: 15px 30px;
    display: flex;
    justify-content: space-between;
    align-items: center;
}

nav a {
    color: white;
    text-decoration: none;
    margin-right: 18px;
    font-weight: bold;
}

nav a:hover {
    color: #ffb703;
}

.account {
    display: flex;
    align-items: center;
    gap: 10px;
}

.logo-circle {
    width: 38px;
    height: 38px;
    border-radius: 50%;
    background: #ff4d00;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 22px;
    box-shadow: 0 0 12px rgba(255, 115, 0, 0.8);
}

.container {
    padding: 30px;
}

.hero {
    background: linear-gradient(135deg, #1f1f1f, #292929);
    padding: 35px;
    border-radius: 20px;
    margin-bottom: 30px;
    text-align: center;
    box-shadow: 0 0 20px rgba(255, 115, 0, 0.25);
}

.hero h2 {
    color: #ffb703;
    font-size: 32px;
}

.filter-box {
    margin-bottom: 25px;
    text-align: center;
}

input, select, button {
    padding: 11px;
    border-radius: 8px;
    border: none;
    margin: 5px;
}

button {
    background: #ff4d00;
    color: white;
    font-weight: bold;
    cursor: pointer;
}

button:hover {
    background: #ff7300;
}

.grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
    gap: 25px;
}

.card {
    background: #1c1c1c;
    border-radius: 18px;
    padding: 25px;
    text-align: center;
    box-shadow: 0 0 15px rgba(255,115,0,0.35);
    transition: 0.3s;
}

.card:hover {
    transform: translateY(-8px);
    box-shadow: 0 0 25px rgba(255,183,3,0.75);
}

.shoe-icon {
    font-size: 55px;
}

.brand {
    color: #ffb703;
    font-weight: bold;
}

.price {
    color: #00ff99;
    font-size: 22px;
    font-weight: bold;
}

.tag {
    display: inline-block;
    background: #ff4d00;
    padding: 7px 14px;
    border-radius: 20px;
    margin: 8px;
    font-size: 13px;
}

.stock {
    color: #ccc;
}

table {
    width: 100%;
    border-collapse: collapse;
    background: #1c1c1c;
    margin-top: 15px;
}

th {
    background: #ff4d00;
}

th, td {
    padding: 13px;
    border: 1px solid #444;
    text-align: center;
}

.form-box {
    background: #1c1c1c;
    max-width: 420px;
    margin: auto;
    padding: 30px;
    border-radius: 18px;
    box-shadow: 0 0 18px rgba(255,115,0,0.4);
    text-align: center;
}

.success {
    background: #123d2a;
    padding: 20px;
    border-radius: 15px;
    color: #00ff99;
    text-align: center;
}

.warning {
    background: #3d1212;
    padding: 20px;
    border-radius: 15px;
    color: #ffb703;
    text-align: center;
}
</style>
"""

def layout(content):
    username = session.get("username")
    role = session.get("role")

    account_section = """
    <div class="account">
        <a href="/login">Login</a>
        <a href="/register">Register</a>
    </div>
    """

    if username:
        account_section = f"""
        <div class="account">
            <div class="logo-circle">👤</div>
            <span>{username} ({role})</span>
            <a href="/logout">Logout</a>
        </div>
        """

    admin_link = "<a href='/admin'>Admin</a>" if role == "admin" else ""

    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>HoopKicks Basketball Shop</title>
        {style}
    </head>
    <body>
        <header>
            <h1>🏀 Dagan Shoes</h1>
            <p>Premium Basketball Shoes Shop 2026</p>
        </header>

        <nav>
            <div>
                <a href="/">Home</a>
                <a href="/cart">Cart</a>
                <a href="/history">Transaction History</a>
                {admin_link}
            </div>
            {account_section}
        </nav>

        <div class="container">
            {content}
        </div>
    </body>
    </html>
    """

@app.route("/")
def home():
    brand = request.args.get("brand", "All")
    brands = sorted(set(p["brand"] for p in products))

    filtered = products if brand == "All" else [p for p in products if p["brand"] == brand]

    cards = ""
    for p in filtered:
        cards += f"""
        <div class="card">
            <div class="shoe-icon">👟</div>
            <h2>{p['name']}</h2>
            <p class="brand">{p['brand']}</p>
            <p class="tag">{p['tag']}</p>
            <p class="price">₱{p['price']:,}</p>
            <p class="stock">Available Stock: {p['stock']}</p>

            <form method="POST" action="/add_to_cart/{p['id']}">
                <button>Add to Cart</button>
            </form>

            <form method="POST" action="/buy_now/{p['id']}">
                <button>Buy Now</button>
            </form>
        </div>
        """

    options = "<option>All</option>"
    for b in brands:
        selected = "selected" if b == brand else ""
        options += f"<option {selected}>{b}</option>"

    content = f"""
    <div class="hero">
        <h2>Just a Dream with a Big Kid</h2>
        <p>New Arrival!! basketball shoes from Nike, Adidas, Puma, Under Armour, and New Balance.</p>
    </div>

    <div class="filter-box">
        <form method="GET">
            <label>Filter by Brand:</label>
            <select name="brand">{options}</select>
            <button type="submit">Search</button>
        </form>
    </div>

    <div class="grid">
        {cards}
    </div>
    """

    return layout(content)

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        if username in users:
            return layout("<div class='warning'><h2>Username already exists.</h2></div>")

        users[username] = {"password": password, "role": "customer"}
        return redirect("/login")

    return layout("""
    <div class="form-box">
        <h2>Create Account</h2>
        <form method="POST">
            <input name="username" placeholder="Username" required><br>
            <input name="password" type="password" placeholder="Password" required><br>
            <button>Register</button>
        </form>
    </div>
    """)

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        if username in users and users[username]["password"] == password:
            session["username"] = username
            session["role"] = users[username]["role"]
            if "cart" not in session:
                session["cart"] = []
            return redirect("/")

        return layout("<div class='warning'><h2>Invalid username or password.</h2></div>")

    return layout("""
    <div class="form-box">
        <h2>Login Account</h2>
        <form method="POST">
            <input name="username" placeholder="Username" required><br>
            <input name="password" type="password" placeholder="Password" required><br>
            <button>Login</button>
        </form>
        <p>Admin Login: <b>admin</b> / <b>admin123</b></p>
    </div>
    """)

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

@app.route("/add_to_cart/<int:product_id>", methods=["POST"])
def add_to_cart(product_id):
    if "username" not in session:
        return redirect("/login")

    cart = session.get("cart", [])
    cart.append(product_id)
    session["cart"] = cart
    return redirect("/cart")

@app.route("/cart")
def cart():
    if "username" not in session:
        return redirect("/login")

    cart = session.get("cart", [])
    cart_items = []

    for item_id in cart:
        for p in products:
            if p["id"] == item_id:
                cart_items.append(p)

    rows = ""
    total = 0

    for p in cart_items:
        total += p["price"]
        rows += f"""
        <tr>
            <td>{p['name']}</td>
            <td>{p['brand']}</td>
            <td>₱{p['price']:,}</td>
        </tr>
        """

    if not rows:
        rows = "<tr><td colspan='3'>Your cart is empty.</td></tr>"

    content = f"""
    <h2>Your Shopping Cart</h2>
    <table>
        <tr>
            <th>Shoe</th>
            <th>Brand</th>
            <th>Price</th>
        </tr>
        {rows}
    </table>

    <h2>Total: ₱{total:,}</h2>

    <form method="POST" action="/checkout">
        <button>Checkout</button>
    </form>
    """

    return layout(content)

@app.route("/checkout", methods=["POST"])
def checkout():
    if "username" not in session:
        return redirect("/login")

    cart = session.get("cart", [])

    if not cart:
        return layout("<div class='warning'><h2>Your cart is empty.</h2></div>")

    for item_id in cart:
        for p in products:
            if p["id"] == item_id:
                if p["stock"] > 0:
                    p["stock"] -= 1
                    orders.append({
                        "customer": session["username"],
                        "product": p["name"],
                        "brand": p["brand"],
                        "price": p["price"],
                        "type": "Checkout Purchase"
                    })

    session["cart"] = []
    return layout("<div class='success'><h2>Checkout successful! Your transaction has been recorded.</h2></div>")

@app.route("/buy_now/<int:product_id>", methods=["POST"])
def buy_now(product_id):
    if "username" not in session:
        return redirect("/login")

    for p in products:
        if p["id"] == product_id:
            if p["stock"] <= 0:
                return layout("<div class='warning'><h2>Sorry, this product is out of stock.</h2></div>")

            p["stock"] -= 1
            orders.append({
                "customer": session["username"],
                "product": p["name"],
                "brand": p["brand"],
                "price": p["price"],
                "type": "Buy Now"
            })

            return layout(f"<div class='success'><h2>You successfully bought {p['name']}!</h2></div>")

    return redirect("/")

@app.route("/history")
def history():
    if "username" not in session:
        return redirect("/login")

    username = session["username"]
    user_orders = [o for o in orders if o["customer"] == username]

    rows = ""
    total = 0

    for o in user_orders:
        total += o["price"]
        rows += f"""
        <tr>
            <td>{o['product']}</td>
            <td>{o['brand']}</td>
            <td>{o['type']}</td>
            <td>₱{o['price']:,}</td>
        </tr>
        """

    if not rows:
        rows = "<tr><td colspan='4'>No transactions yet.</td></tr>"

    content = f"""
    <h2>Transaction History</h2>
    <table>
        <tr>
            <th>Product</th>
            <th>Brand</th>
            <th>Transaction Type</th>
            <th>Amount</th>
        </tr>
        {rows}
    </table>

    <h2>Total Spent: ₱{total:,}</h2>
    """

    return layout(content)

@app.route("/admin")
def admin():
    if session.get("role") != "admin":
        return redirect("/login")

    product_rows = ""
    for p in products:
        product_rows += f"""
        <tr>
            <td>{p['id']}</td>
            <td>{p['name']}</td>
            <td>{p['brand']}</td>
            <td>₱{p['price']:,}</td>
            <td>{p['stock']}</td>
        </tr>
        """

    order_rows = ""
    total_sales = 0

    for o in orders:
        total_sales += o["price"]
        order_rows += f"""
        <tr>
            <td>{o['customer']}</td>
            <td>{o['product']}</td>
            <td>{o['brand']}</td>
            <td>{o['type']}</td>
            <td>₱{o['price']:,}</td>
        </tr>
        """

    if not order_rows:
        order_rows = "<tr><td colspan='5'>No customer orders yet.</td></tr>"

    content = f"""
    <h2>Admin Dashboard</h2>

    <h3>Total Sales: ₱{total_sales:,}</h3>

    <h3>Product Inventory</h3>
    <table>
        <tr>
            <th>ID</th>
            <th>Shoe</th>
            <th>Brand</th>
            <th>Price</th>
            <th>Stock</th>
        </tr>
        {product_rows}
    </table>

    <h3>All Transaction History</h3>
    <table>
        <tr>
            <th>Customer</th>
            <th>Product</th>
            <th>Brand</th>
            <th>Transaction Type</th>
            <th>Amount</th>
        </tr>
        {order_rows}
    </table>
    """

    return layout(content)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)