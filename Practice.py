from flask import Flask, request, redirect, session, url_for
from datetime import datetime
import os
import random

app = Flask(__name__)
app.secret_key = "dagan_shop_secret"

users = {
    "admin": {
        "password": "admin123",
        "role": "admin",
        "fullname": "System Administrator",
        "address": "Dagan Shop Office"
    }
}

orders = []
wishlist_items = {}

products = [
    # BASKETBALL SHOES
    {
        "id": 1, "name": "Nike GT Cut 3 Turbo", "brand": "Nike", "category": "Basketball Shoes",
        "price": 10995,
        "image": "https://th.bing.com/th/id/OIP.ErxTF4eF9gjO4oh9TfOJNQHaFL?r=0&o=7rm=3&rs=1&pid=ImgDetMain&o=7&rm=3",
        "sizes": {"7": 5, "8": 6, "9": 5, "10": 3, "11": 2},
        "description": "Fast basketball shoes for quick cuts and explosive moves.",
        "trending": True, "new_arrival": True, "rating": 4.8, "reviews": 315
    },
    {
        "id": 2, "name": "Nike Sabrina 3", "brand": "Nike", "category": "Basketball Shoes",
        "price": 8995,
        "image": "https://static.nike.com/a/images/t_default/e5b0f445-18e4-4437-a7d0-ae9f3d444d34/SABRINA+3.png",
        "sizes": {"7": 4, "8": 6, "9": 4, "10": 3},
        "description": "Lightweight basketball shoes with strong lockdown.",
        "trending": True, "new_arrival": True, "rating": 4.9, "reviews": 280
    },
    {
        "id": 3, "name": "Nike Ja 3", "brand": "Nike", "category": "Basketball Shoes",
        "price": 8495,
        "image": "https://www.sneakerfiles.com/wp-content/uploads/2025/07/nike-ja-3-white-coconut-milk-HF2793-101-release-info-1024x725.jpg",
        "sizes": {"7": 3, "8": 5, "9": 5, "10": 4},
        "description": "Explosive shoes for guards and fast players.",
        "trending": True, "new_arrival": True, "rating": 4.7, "reviews": 245
    },
    {
        "id": 4, "name": "Nike Book 1", "brand": "Nike", "category": "Basketball Shoes",
        "price": 8995,
        "image": "https://tse1.mm.bing.net/th/id/OIP.5Lqo3KF1-D55hB6iWqqBPAHaE8?r=0&rs=1&pid=ImgDetMain&o=7&rm=3",
        "sizes": {"7": 3, "8": 4, "9": 5, "10": 3},
        "description": "Premium basketball shoes with lifestyle appeal.",
        "trending": True, "new_arrival": False, "rating": 4.6, "reviews": 190
    },
    {
        "id": 5, "name": "Adidas AE 1", "brand": "Adidas", "category": "Basketball Shoes",
        "price": 8995,
        "image": "https://weartesters.com/uploads/2024/07/adidas-ae-1-low-overall-1160x587.png",
        "sizes": {"7": 4, "8": 6, "9": 5, "10": 4},
        "description": "Powerful basketball shoes built for speed and impact.",
        "trending": True, "new_arrival": True, "rating": 4.9, "reviews": 370
    },
    {
        "id": 6, "name": "Adidas Harden Vol. 10", "brand": "Adidas", "category": "Basketball Shoes",
        "price": 8995,
        "image": "https://www.sneakerfiles.com/wp-content/uploads/2025/08/adidas-harden-vol-10-white-1024x725.jpg",
        "sizes": {"7": 3, "8": 5, "9": 5, "10": 3},
        "description": "Court-ready shoes for control and step-backs.",
        "trending": True, "new_arrival": True, "rating": 4.8, "reviews": 310
    },
    {
        "id": 7, "name": "Puma MB.05", "brand": "Puma", "category": "Basketball Shoes",
        "price": 8495,
        "image": "https://www.nicekicks.com/files/2024/02/puma-lamelo-ball-mb-01-iridescent-309755-01-0-1200x800.jpg",
        "sizes": {"7": 3, "8": 5, "9": 4, "10": 3},
        "description": "Bold basketball shoes for performance and streetwear.",
        "trending": True, "new_arrival": True, "rating": 4.8, "reviews": 260
    },
    {
        "id": 8, "name": "Titan Dylan Harper Basketball Shoes", "brand": "Titan", "category": "Basketball Shoes",
        "price": 7995,
        "image": "https://th.bing.com/th?id=OIF.ePVHxxJHmA%2b5NU9WqfKCHA&r=0&rs=1&pid=ImgDetMain&o=7&rm=3",
        "sizes": {"7": 4, "8": 6, "9": 5, "10": 3, "11": 2},
        "description": "Trending Titan basketball shoes inspired by Dylan Harper.",
        "trending": True, "new_arrival": True, "rating": 4.8, "reviews": 210
    },

    # CASUAL SHOES
    {
        "id": 9, "name": "Adidas Samba OG", "brand": "Adidas", "category": "Casual Shoes",
        "price": 5995,
        "image": "https://assets.adidas.com/images/w_500,f_auto,q_auto/7e9202b4c47d43cd966a06747fece7b9_9366/SAMBA_OG_SHOES_White_IH9059_09_standard.jpg",
        "sizes": {"6": 4, "7": 5, "8": 5, "9": 4, "10": 2},
        "description": "Classic casual sneakers for everyday streetwear.",
        "trending": True, "new_arrival": False, "rating": 4.8, "reviews": 410
    },
    {
        "id": 10, "name": "Nike Vomero 5", "brand": "Nike", "category": "Casual Shoes",
        "price": 8995,
        "image": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcS89deJ5rCffTmfvJi8j8PYampZHjY_M_1WkSF3cbAfqvrJvIS0P-JuLoZG&s=10",
        "sizes": {"6": 3, "7": 5, "8": 5, "9": 4, "10": 2},
        "description": "Comfortable lifestyle sneakers with running-shoe style.",
        "trending": True, "new_arrival": False, "rating": 4.9, "reviews": 380
    },
    {
        "id": 11, "name": "New Balance 530", "brand": "New Balance", "category": "Casual Shoes",
        "price": 5995,
        "image": "https://www.footlocker.ph/media/catalog/product/0/8/0803-NEWMR530SGD00W11H-1.jpg?width=300&height=300&quality=80&fit=cover",
        "sizes": {"6": 3, "7": 5, "8": 5, "9": 4},
        "description": "Popular retro runners for daily casual wear.",
        "trending": True, "new_arrival": False, "rating": 4.8, "reviews": 330
    },
    {
        "id": 12, "name": "Asics Gel-Kayano 14", "brand": "Asics", "category": "Casual Shoes",
        "price": 8995,
        "image": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRB_3mNgIpQPLsIdusYtdj5CoxYI8ZZOgEiebpZNL7nahQPp2AX5KjXOks&s=10",
        "sizes": {"6": 3, "7": 4, "8": 5, "9": 3},
        "description": "Retro running sneakers with lifestyle comfort.",
        "trending": True, "new_arrival": True, "rating": 4.8, "reviews": 300
    },
    {
        "id": 13, "name": "Onitsuka Tiger Mexico 66", "brand": "Onitsuka Tiger", "category": "Casual Shoes",
        "price": 6995,
        "image": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSDYj_pri6zYs79VEhXEkoHUW9ELTXpC5u-Md3MBRjyJt4ULJmq5WLKs-80&s=10",
        "sizes": {"6": 3, "7": 5, "8": 4, "9": 3},
        "description": "Classic low-profile sneakers for clean outfits.",
        "trending": True, "new_arrival": False, "rating": 4.8, "reviews": 360
    },

    # CLOGS / CROCS
    {
        "id": 14, "name": "Crocs Echo Clog", "brand": "Crocs", "category": "Clogs",
        "price": 4495,
        "image": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTNygTayem4lQb8aPX1VZR1FQmQAgoIalZPdMAJFJOf0w&s=10",
        "sizes": {"6": 4, "7": 5, "8": 5, "9": 4, "10": 3},
        "description": "Trending comfortable clogs with bold styling.",
        "trending": True, "new_arrival": True, "rating": 4.8, "reviews": 290
    },
    {
        "id": 15, "name": "Classic Clogs", "brand": "Crocs", "category": "Clogs",
        "price": 3495,
        "image": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTaJ_cUEK0LuEO2bN-_cQayIAOt3MPPH5-CGZ6Y-rGVZQnRikCK_wSENek&s=10",
        "sizes": {"6": 5, "7": 6, "8": 6, "9": 4, "10": 3},
        "description": "Comfortable everyday clogs for casual use.",
        "trending": True, "new_arrival": False, "rating": 4.7, "reviews": 550
    },
    {
        "id": 16, "name": "Crocs", "brand": "Nike", "category": "Clogs",
        "price": 3995,
        "image": "https://www.jdsports.com.ph/cdn/shop/files/yR8.jpg?v=1759326830&width=5000",
        "sizes": {"6": 3, "7": 4, "8": 5, "9": 3},
        "description": "Minimal recovery mule for comfort and casual wear.",
        "trending": True, "new_arrival": True, "rating": 4.6, "reviews": 175
    },

    # NEW ERA CAPS
    {
        "id": 17, "name": "NY Yankees Black 59FIFTY", "brand": "New Era", "category": "New Era Cap",
        "price": 3495,
        "image": "https://neweracap.ph/cdn/shop/files/14897776_02265776_2_1000x.jpg?v=1762444015",
        "sizes": {"Free Size": 12},
        "description": "Classic New Era fitted cap with Yankees logo.",
        "trending": True, "new_arrival": False, "rating": 4.8, "reviews": 320
    },
    {
        "id": 18, "name": "NYK Championship Cap", "brand": "New Era", "category": "New Era Cap",
        "price": 3495,
        "image": "https://neweracap.ph/cdn/shop/files/ny_3_1000x.jpg?v=1781399750",
        "sizes": {"Free Size": 10},
        "description": "Iconic Dodgers New Era cap for streetwear.",
        "trending": True, "new_arrival": False, "rating": 4.8, "reviews": 280
    },
    {
        "id": 19, "name": "Lakers Snapback Cap", "brand": "New Era", "category": "New Era Cap",
        "price": 2795,
        "image": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQi9i_E_I7iXqJ8E1TqSnVC-ZGgxZAeNHZbHQ-yHoOhVw&s=10",
        "sizes": {"Free Size": 11},
        "description": "Lakers snapback cap for basketball fans.",
        "trending": True, "new_arrival": True, "rating": 4.7, "reviews": 210
    },

    # JACKETS
    {
        "id": 20, "name": "Nike Jacket", "brand": "Nike", "category": "Jackets",
        "price": 4595,
        "image": "https://m.media-amazon.com/images/I/51OpumKGjPL._AC_SL1400_.jpg",
        "sizes": {"S": 4, "M": 5, "L": 4, "XL": 2},
        "description": "Warm athletic jacket for pre-game and streetwear use.",
        "trending": False, "new_arrival": True, "rating": 4.5, "reviews": 120
    },
    {
        "id": 21, "name": "Adidas Jacket", "brand": "Adidas", "category": "Jackets",
        "price": 4995,
        "image": "https://assets.adidas.com/images/w_600,f_auto,q_auto/f8a6da9d9b524a968959ad11016c52c2_9366/adidas_Z.N.E._Sportswear_Hoodie_Black_GT9780_01_laydown.jpg",
        "sizes": {"S": 3, "M": 5, "L": 4, "XL": 2},
        "description": "Classic varsity-inspired jacket with a sporty look.",
        "trending": True, "new_arrival": False, "rating": 4.6, "reviews": 145
    },
]

style = """
<style>
* { box-sizing: border-box; }

body {
    margin: 0;
    font-family: 'Segoe UI', Arial, sans-serif;
    background: #0c0c0c;
    color: white;
}

header {
    background: linear-gradient(135deg, #ff4d00, #ffb703);
    padding: 35px;
    text-align: center;
}

header h1 {
    margin: 0;
    font-size: 46px;
}

header p {
    margin: 8px 0 0;
    font-size: 17px;
}

nav {
    background: #050505;
    padding: 16px 32px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 15px;
}

nav a {
    color: white;
    text-decoration: none;
    margin-right: 18px;
    font-weight: bold;
}

nav a:hover { color: #ffb703; }

.account {
    display: flex;
    align-items: center;
    gap: 10px;
    flex-wrap: wrap;
}

.logo-circle {
    background: #ff4d00;
    width: 42px;
    height: 42px;
    border-radius: 50%;
    display: flex;
    justify-content: center;
    align-items: center;
}

.container { padding: 30px; }

.hero {
    background: linear-gradient(135deg, #1e1e1e, #292929);
    padding: 35px;
    border-radius: 22px;
    text-align: center;
    margin-bottom: 25px;
    box-shadow: 0 0 25px rgba(255,115,0,0.25);
}

.hero h2 {
    color: #ffb703;
    font-size: 34px;
}

.filter-box {
    text-align: center;
    background: #181818;
    padding: 18px;
    border-radius: 15px;
    margin-bottom: 25px;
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

button:hover { background: #ff7300; }

.category-tabs {
    display: flex;
    gap: 10px;
    flex-wrap: wrap;
    justify-content: center;
    margin-bottom: 25px;
}

.category-tabs a {
    background: #1b1b1b;
    color: white;
    padding: 12px 18px;
    border-radius: 25px;
    text-decoration: none;
    font-weight: bold;
    border: 1px solid #ff4d00;
}

.category-tabs a:hover {
    background: #ff4d00;
}

.grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
    gap: 22px;
}

.card {
    background: #1b1b1b;
    padding: 20px;
    border-radius: 18px;
    text-align: center;
    box-shadow: 0 0 15px rgba(255,115,0,0.30);
    transition: 0.25s;
}

.card:hover {
    transform: translateY(-5px);
    box-shadow: 0 0 24px rgba(255,183,3,0.60);
}

.product-img {
    width: 100%;
    height: 195px;
    object-fit: cover;
    border-radius: 15px;
    background: white;
}

.detail-img {
    width: 100%;
    max-width: 430px;
    height: 340px;
    object-fit: cover;
    border-radius: 20px;
    background: white;
}

.brand { color: #ffb703; font-weight: bold; }
.category { color: #aaa; }

.price {
    color: #00ff99;
    font-size: 22px;
    font-weight: bold;
}

.badge {
    display: inline-block;
    background: #ff4d00;
    padding: 6px 12px;
    border-radius: 20px;
    margin: 4px;
    font-size: 13px;
    font-weight: bold;
}

.badge-new { background: #2869ff; }
.badge-rating { background: #1f8f4d; }
.badge-wishlist { background: #ff2d75; }

table {
    width: 100%;
    border-collapse: collapse;
    background: #1c1c1c;
    margin-top: 15px;
}

th { background: #ff4d00; }

th, td {
    padding: 12px;
    border: 1px solid #444;
    text-align: center;
}

.form-box {
    background: #1c1c1c;
    max-width: 500px;
    margin: auto;
    padding: 30px;
    border-radius: 18px;
    text-align: center;
    box-shadow: 0 0 18px rgba(255,115,0,0.4);
}

.success {
    background: #123d2a;
    color: #00ff99;
    padding: 25px;
    border-radius: 15px;
    text-align: center;
}

.warning {
    background: #3d1212;
    color: #ffb703;
    padding: 25px;
    border-radius: 15px;
    text-align: center;
}

.two-column {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 35px;
}

.admin-actions a {
    display: inline-block;
    background: #ff4d00;
    padding: 8px 12px;
    color: white;
    border-radius: 8px;
    margin: 3px;
    text-decoration: none;
}

@media(max-width: 800px) {
    nav { flex-direction: column; }
    .two-column { grid-template-columns: 1fr; }
}
</style>
"""

def find_product(product_id):
    for product in products:
        if product["id"] == product_id:
            return product
    return None

def total_stock(product):
    return sum(product["sizes"].values())

def generate_tracking_number():
    return "DGN-" + str(random.randint(100000, 999999))

def product_badges(p):
    badges = ""
    if p.get("trending"):
        badges += "<span class='badge'>🔥 TRENDING 2026</span>"
    if p.get("new_arrival"):
        badges += "<span class='badge badge-new'>🆕 NEW ARRIVAL</span>"
    badges += f"<span class='badge badge-rating'>⭐ {p.get('rating', 4.5)} ({p.get('reviews', 0)} reviews)</span>"
    return badges

def layout(content):
    username = session.get("username")
    role = session.get("role")

    if username:
        account = f"""
        <div class="account">
            <div class="logo-circle">👤</div>
            <span>{username} ({role})</span>
            <a href="/profile">Profile</a>
            <a href="/logout">Logout</a>
        </div>
        """
    else:
        account = """
        <div>
            <a href="/login">Login</a>
            <a href="/register">Register</a>
        </div>
        """

    admin_link = "<a href='/admin'>Admin</a>" if role == "admin" else ""

    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Dagan Shoes</title>
        {style}
    </head>
    <body>
        <header>
            <h1>🏀 Dagan Shoes</h1>
            <p>Basketball Shoes • Casual Shoes • Clogs • New Era Caps • Jackets</p>
        </header>

        <nav>
            <div>
                <a href="/">Home</a>
                <a href="/cart">Cart</a>
                <a href="/wishlist">Wishlist</a>
                <a href="/history">Transaction History</a>
                <a href="/track">Track Order</a>
                {admin_link}
            </div>
            {account}
        </nav>

        <div class="container">
            {content}
        </div>
    </body>
    </html>
    """

@app.route("/")
def home():
    search = request.args.get("search", "").lower()
    brand = request.args.get("brand", "All")
    category = request.args.get("category", "All")

    brands = sorted(set(p["brand"] for p in products))
    categories = sorted(set(p["category"] for p in products))

    filtered = products

    if search:
        filtered = [
            p for p in filtered
            if search in p["name"].lower()
            or search in p["brand"].lower()
            or search in p["category"].lower()
        ]

    if brand != "All":
        filtered = [p for p in filtered if p["brand"] == brand]

    if category != "All":
        filtered = [p for p in filtered if p["category"] == category]

    cards = ""

    for p in filtered:
        size_options = ""
        for size, stock in p["sizes"].items():
            if stock > 0:
                size_options += f"<option value='{size}'>{size} - {stock} stocks</option>"
            else:
                size_options += f"<option disabled>{size} - Out of Stock</option>"

        cards += f"""
        <div class="card">
            <img src="{p['image']}" class="product-img" loading="lazy">
            <div>{product_badges(p)}</div>
            <h2>{p['name']}</h2>
            <p class="brand">{p['brand']}</p>
            <p class="category">{p['category']}</p>
            <p class="price">₱{p['price']:,}</p>
            <p>Total Stock: {total_stock(p)}</p>

            <a href="/product/{p['id']}" style="color:#ffb703;">View Details</a>

            <form method="POST" action="/wishlist/{p['id']}">
                <button type="submit">❤️ Add to Wishlist</button>
            </form>

            <form method="POST" action="/add_to_cart/{p['id']}">
                <select name="size" required>{size_options}</select>
                <input type="number" name="quantity" value="1" min="1" required>
                <button>Add to Cart</button>
            </form>

            <form method="POST" action="/payment/{p['id']}">
                <select name="size" required>{size_options}</select>
                <input type="number" name="quantity" value="1" min="1" required>
                <button>Buy Now</button>
            </form>
        </div>
        """

    if not cards:
        cards = "<div class='warning'><h2>No products found.</h2></div>"

    brand_options = "<option>All</option>"
    for b in brands:
        selected = "selected" if b == brand else ""
        brand_options += f"<option {selected}>{b}</option>"

    category_options = "<option>All</option>"
    for c in categories:
        selected = "selected" if c == category else ""
        category_options += f"<option {selected}>{c}</option>"

    category_tabs = "<div class='category-tabs'><a href='/'>All</a>"
    for c in categories:
        category_tabs += f"<a href='/?category={c}'>{c}</a>"
    category_tabs += "</div>"

    content = f"""
    <div class="hero">
        <h2>Just a Dream with a Big Kid</h2>
        <p>Now with real online images, more product categories, wishlist, payment window, and transaction history.</p>
        <p>🔥 Trending Products | 🆕 New Arrivals | 🛍️ {len(products)} Total Products</p>
    </div>

    {category_tabs}

    <div class="filter-box">
        <form method="GET">
            <input type="text" name="search" placeholder="Search product..." value="{search}">
            <select name="brand">{brand_options}</select>
            <select name="category">{category_options}</select>
            <button>Search / Filter</button>
        </form>
    </div>

    <div class="grid">
        {cards}
    </div>
    """

    return layout(content)

@app.route("/product/<int:product_id>")
def product_detail(product_id):
    p = find_product(product_id)

    if not p:
        return layout("<div class='warning'><h2>Product not found.</h2></div>")

    stock_list = ""
    size_options = ""

    for size, stock in p["sizes"].items():
        stock_list += f"<span class='badge'>Size {size}: {stock}</span>"
        if stock > 0:
            size_options += f"<option value='{size}'>{size} - {stock} stocks</option>"

    content = f"""
    <div class="two-column">
        <div>
            <img src="{p['image']}" class="detail-img">
        </div>

        <div>
            <div>{product_badges(p)}</div>
            <h1>{p['name']}</h1>
            <p class="brand">{p['brand']}</p>
            <p class="category">{p['category']}</p>
            <h2 class="price">₱{p['price']:,}</h2>
            <p>{p['description']}</p>

            <h3>Available Stocks</h3>
            {stock_list}

            <form method="POST" action="/wishlist/{p['id']}">
                <br>
                <button type="submit">❤️ Add to Wishlist</button>
            </form>

            <form method="POST" action="/add_to_cart/{p['id']}">
                <select name="size" required>{size_options}</select>
                <input type="number" name="quantity" value="1" min="1" required>
                <button>Add to Cart</button>
            </form>

            <form method="POST" action="/payment/{p['id']}">
                <select name="size" required>{size_options}</select>
                <input type="number" name="quantity" value="1" min="1" required>
                <button>Buy Now</button>
            </form>
        </div>
    </div>
    """

    return layout(content)

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        fullname = request.form["fullname"]
        address = request.form["address"]

        if username in users:
            return layout("<div class='warning'><h2>Username already exists.</h2></div>")

        users[username] = {
            "password": password,
            "role": "customer",
            "fullname": fullname,
            "address": address
        }

        return redirect("/login")

    return layout("""
    <div class="form-box">
        <h2>Create Account</h2>
        <form method="POST">
            <input name="fullname" placeholder="Full Name" required><br>
            <input name="address" placeholder="Address" required><br>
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
        <h2>Login</h2>
        <form method="POST">
            <input name="username" placeholder="Username" required><br>
            <input name="password" type="password" placeholder="Password" required><br>
            <button>Login</button>
        </form>
        <p><b>Admin:</b> admin / admin123</p>
    </div>
    """)

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

@app.route("/profile")
def profile():
    if "username" not in session:
        return redirect("/login")

    user = users[session["username"]]

    return layout(f"""
    <div class="form-box">
        <h2>Customer Profile</h2>
        <div class="logo-circle" style="margin:auto;">👤</div>
        <p><b>Username:</b> {session['username']}</p>
        <p><b>Full Name:</b> {user['fullname']}</p>
        <p><b>Address:</b> {user['address']}</p>
        <p><b>Role:</b> {user['role']}</p>
    </div>
    """)

@app.route("/wishlist/<int:product_id>", methods=["POST"])
def add_wishlist(product_id):
    if "username" not in session:
        return redirect("/login")

    username = session["username"]
    if username not in wishlist_items:
        wishlist_items[username] = []

    if product_id not in wishlist_items[username]:
        wishlist_items[username].append(product_id)

    return redirect("/wishlist")

@app.route("/wishlist")
def wishlist():
    if "username" not in session:
        return redirect("/login")

    username = session["username"]
    ids = wishlist_items.get(username, [])
    items = [p for p in products if p["id"] in ids]

    cards = ""

    for p in items:
        cards += f"""
        <div class="card">
            <img src="{p['image']}" class="product-img" loading="lazy">
            <h2>{p['name']}</h2>
            <p class="brand">{p['brand']}</p>
            <p class="category">{p['category']}</p>
            <p class="price">₱{p['price']:,}</p>
            <a href="/product/{p['id']}" style="color:#ffb703;">View Details</a>
            <br><br>
            <a href="/remove_wishlist/{p['id']}" style="color:#ffb703;">Remove</a>
        </div>
        """

    if not cards:
        cards = "<div class='warning'><h2>Your wishlist is empty.</h2></div>"

    return layout(f"""
    <h2>❤️ My Wishlist</h2>
    <div class="grid">{cards}</div>
    """)

@app.route("/remove_wishlist/<int:product_id>")
def remove_wishlist(product_id):
    if "username" not in session:
        return redirect("/login")

    username = session["username"]
    if username in wishlist_items and product_id in wishlist_items[username]:
        wishlist_items[username].remove(product_id)

    return redirect("/wishlist")

@app.route("/add_to_cart/<int:product_id>", methods=["POST"])
def add_to_cart(product_id):
    if "username" not in session:
        return redirect("/login")

    product = find_product(product_id)
    size = request.form["size"]
    quantity = int(request.form["quantity"])

    if product["sizes"].get(size, 0) < quantity:
        return layout("<div class='warning'><h2>Not enough stock for selected size.</h2></div>")

    cart = session.get("cart", [])
    cart.append({"product_id": product_id, "size": size, "quantity": quantity})
    session["cart"] = cart

    return redirect("/cart")

@app.route("/cart")
def cart():
    if "username" not in session:
        return redirect("/login")

    rows = ""
    total = 0

    for index, item in enumerate(session.get("cart", [])):
        p = find_product(item["product_id"])
        subtotal = p["price"] * item["quantity"]
        total += subtotal

        rows += f"""
        <tr>
            <td><img src="{p['image']}" width="80"></td>
            <td>{p['name']}</td>
            <td>{p['brand']}</td>
            <td>{p['category']}</td>
            <td>{item['size']}</td>
            <td>{item['quantity']}</td>
            <td>₱{subtotal:,}</td>
            <td><a href="/remove_cart/{index}" style="color:#ffb703;">Remove</a></td>
        </tr>
        """

    if not rows:
        rows = "<tr><td colspan='8'>Your cart is empty.</td></tr>"

    return layout(f"""
    <h2>Your Cart</h2>
    <table>
        <tr>
            <th>Image</th>
            <th>Product</th>
            <th>Brand</th>
            <th>Category</th>
            <th>Size</th>
            <th>Qty</th>
            <th>Subtotal</th>
            <th>Action</th>
        </tr>
        {rows}
    </table>

    <h2>Total: ₱{total:,}</h2>

    <form method="GET" action="/cart_payment">
        <button>Proceed to Payment</button>
    </form>
    """)

@app.route("/remove_cart/<int:index>")
def remove_cart(index):
    cart = session.get("cart", [])

    if 0 <= index < len(cart):
        cart.pop(index)

    session["cart"] = cart
    return redirect("/cart")

@app.route("/payment/<int:product_id>", methods=["POST"])
def payment(product_id):
    if "username" not in session:
        return redirect("/login")

    p = find_product(product_id)
    size = request.form["size"]
    quantity = int(request.form["quantity"])
    subtotal = p["price"] * quantity

    if p["sizes"].get(size, 0) < quantity:
        return layout("<div class='warning'><h2>Not enough stock available.</h2></div>")

    user = users[session["username"]]

    return layout(f"""
    <div class="form-box">
        <h2>Payment Window</h2>
        <img src="{p['image']}" width="220">
        <h3>{p['name']}</h3>
        <p>{p['brand']} | {p['category']}</p>
        <p>Size: {size}</p>
        <p>Quantity: {quantity}</p>
        <h2>Amount: ₱{subtotal:,}</h2>

        <form method="POST" action="/confirm_payment">
            <input type="hidden" name="product_id" value="{p['id']}">
            <input type="hidden" name="size" value="{size}">
            <input type="hidden" name="quantity" value="{quantity}">

            <select name="payment_method" required>
                <option value="">Select Payment Method</option>
                <option>Cash on Delivery</option>
                <option>GCash</option>
                <option>Credit Card</option>
                <option>Bank Transfer</option>
            </select><br>

            <input name="customer_name" value="{user['fullname']}" placeholder="Full Name" required><br>
            <input name="address" value="{user['address']}" placeholder="Delivery Address" required><br>

            <button>Confirm Payment</button>
        </form>
    </div>
    """)

@app.route("/confirm_payment", methods=["POST"])
def confirm_payment():
    if "username" not in session:
        return redirect("/login")

    product_id = int(request.form["product_id"])
    size = request.form["size"]
    quantity = int(request.form["quantity"])
    payment_method = request.form["payment_method"]
    customer_name = request.form["customer_name"]
    address = request.form["address"]

    p = find_product(product_id)

    if p["sizes"].get(size, 0) < quantity:
        return layout("<div class='warning'><h2>Selected size has insufficient stock.</h2></div>")

    p["sizes"][size] -= quantity
    now = datetime.now()
    tracking = generate_tracking_number()

    orders.append({
    "tracking": tracking,
    "customer": session["username"],
    "customer_name": customer_name,
    "address": address,
    "product": p["name"],
    "brand": p["brand"],
    "category": p["category"],
    "size": size,
    "quantity": quantity,
    "price": p["price"],
    "subtotal": p["price"] * quantity,
    "payment_method": payment_method,
    "date": now.strftime("%B %d, %Y"),
    "time": now.strftime("%I:%M:%S %p"),
    "datetime": now,
    "status": "Processing",
    "type": "Single Purchase"
})

    return layout(f"""
    <div class="success">
        <h2>Payment Confirmed!</h2>
        <p>Your order has been successfully recorded.</p>
        <h3>Tracking Number: {tracking}</h3>
        <a href="/history" style="color:white;">View Transaction History</a>
    </div>
    """)

@app.route("/cart_payment")
def cart_payment():
    if "username" not in session:
        return redirect("/login")

    cart_items = session.get("cart", [])

    if not cart_items:
        return layout("<div class='warning'><h2>Your cart is empty.</h2></div>")

    total = 0
    summary = ""

    for item in cart_items:
        p = find_product(item["product_id"])
        subtotal = p["price"] * item["quantity"]
        total += subtotal
        summary += f"<p>{p['name']} - Size {item['size']} - Qty {item['quantity']} - ₱{subtotal:,}</p>"

    user = users[session["username"]]

    return layout(f"""
    <div class="form-box">
        <h2>Cart Payment Window</h2>
        {summary}
        <h2>Total: ₱{total:,}</h2>

        <form method="POST" action="/checkout">
            <select name="payment_method" required>
                <option value="">Select Payment Method</option>
                <option>Cash on Delivery</option>
                <option>GCash</option>
                <option>Credit Card</option>
                <option>Bank Transfer</option>
            </select><br>

            <input name="customer_name" value="{user['fullname']}" placeholder="Full Name" required><br>
            <input name="address" value="{user['address']}" placeholder="Delivery Address" required><br>

            <button>Confirm Cart Payment</button>
        </form>
    </div>
    """)

@app.route("/checkout", methods=["POST"])
def checkout():
    if "username" not in session:
        return redirect("/login")

    cart_items = session.get("cart", [])

    if not cart_items:
        return layout("<div class='warning'><h2>Your cart is empty.</h2></div>")

    payment_method = request.form["payment_method"]
    customer_name = request.form["customer_name"]
    address = request.form["address"]
    now = datetime.now()
    tracking = generate_tracking_number()

    for item in cart_items:
        p = find_product(item["product_id"])
        size = item["size"]
        quantity = item["quantity"]

        if not p:
            return layout("<div class='warning'><h2>Product not found.</h2></div>")

        if p["sizes"].get(size, 0) < quantity:
            return layout(f"<div class='warning'><h2>Not enough stock for {p['name']} size {size}.</h2></div>")

    for item in cart_items:
        p = find_product(item["product_id"])
        size = item["size"]
        quantity = item["quantity"]

        p["sizes"][size] -= quantity

        orders.append({
            "tracking": tracking,
            "customer": session["username"],
            "customer_name": customer_name,
            "address": address,
            "product": p["name"],
            "brand": p["brand"],
            "category": p["category"],
            "size": size,
            "quantity": quantity,
            "price": p["price"],
            "subtotal": p["price"] * quantity,
            "payment_method": payment_method,
            "date": now.strftime("%B %d, %Y"),
            "time": now.strftime("%I:%M:%S %p"),
            "status": "Processing",
            "type": "Cart Checkout"
        })

    session["cart"] = []

    return layout(f"""
    <div class="success">
        <h2>Cart Payment Confirmed!</h2>
        <p>Your order has been successfully recorded.</p>
        <h3>Tracking Number: {tracking}</h3>
        <a href="/history" style="color:white;">View Transaction History</a>
    </div>
    """)

@app.route("/history")
def history():
    if "username" not in session:
        return redirect("/login")

    user_orders = [o for o in orders if o["customer"] == session["username"]]
    rows = ""
    total = 0

    for o in user_orders:
        total += o["subtotal"]
        rows += f"""
        <tr>
            <td>{o['tracking']}</td>
            <td>{o['date']}</td>
            <td>{o['time']}</td>
            <td>{o['product']}</td>
            <td>{o['brand']}</td>
            <td>{o['category']}</td>
            <td>{o['size']}</td>
            <td>{o['quantity']}</td>
            <td>{o['payment_method']}</td>
            <td>{o['status']}</td>
            <td>₱{o['subtotal']:,}</td>
        </tr>
        """

    if not rows:
        rows = "<tr><td colspan='11'>No transactions yet.</td></tr>"

    return layout(f"""
    <h2>Transaction History</h2>
    <table>
        <tr>
            <th>Tracking</th>
            <th>Date</th>
            <th>Time</th>
            <th>Product</th>
            <th>Brand</th>
            <th>Category</th>
            <th>Size</th>
            <th>Qty</th>
            <th>Payment</th>
            <th>Status</th>
            <th>Amount</th>
        </tr>
        {rows}
    </table>
    <h2>Total Spent: ₱{total:,}</h2>
    """)

@app.route("/track", methods=["GET", "POST"])
def track():
    result = ""

    if request.method == "POST":
        tracking = request.form["tracking"]
        found = [o for o in orders if o["tracking"] == tracking]

        if found:
            first = found[0]
            result = f"""
            <div class="success">
                <h2>Order Found</h2>
                <p><b>Tracking:</b> {tracking}</p>
                <p><b>Status:</b> {first['status']}</p>
                <p><b>Customer:</b> {first['customer_name']}</p>
                <p><b>Date:</b> {first['date']} at {first['time']}</p>
            </div>
            """
        else:
            result = "<div class='warning'><h2>No order found with that tracking number.</h2></div>"

    return layout(f"""
    <div class="form-box">
        <h2>Track Order</h2>
        <form method="POST">
            <input name="tracking" placeholder="Enter tracking number" required>
            <button>Track</button>
        </form>
    </div>
    <br>
    {result}
    """)

@app.route("/admin")
def admin():
    if session.get("role") != "admin":
        return redirect("/login")

    product_rows = ""
    for p in products:
        stock_text = ""
        for size, stock in p["sizes"].items():
            stock_text += f"Size {size}: {stock}<br>"

        product_rows += f"""
        <tr>
            <td><img src="{p['image']}" width="80"></td>
            <td>{p['name']}</td>
            <td>{p['brand']}</td>
            <td>{p['category']}</td>
            <td>₱{p['price']:,}</td>
            <td>{stock_text}</td>
            <td>{p.get('rating', 0)} ⭐</td>
            <td class="admin-actions">
                <a href="/admin/edit/{p['id']}">Edit</a>
                <a href="/admin/delete/{p['id']}">Delete</a>
            </td>
        </tr>
        """

    order_rows = ""
    total_sales = 0

    for o in sorted(orders, key=lambda x: x["datetime"], reverse=True):
        total_sales += o["subtotal"]
        order_rows += f"""
        <tr>
            <td>{o['tracking']}</td>
            <td>{o['date']}</td>
            <td>{o['time']}</td>
            <td>{o['customer']}</td>
            <td>{o['product']}</td>
            <td>{o['quantity']}</td>
            <td>{o['payment_method']}</td>
            <td>{o['status']}</td>
            <td>₱{o['subtotal']:,}</td>
        </tr>
        """

    if not order_rows:
        order_rows = "<tr><td colspan='9'>No orders yet.</td></tr>"

    return layout(f"""
    <h2>Admin Dashboard</h2>
    <h3>Total Products: {len(products)}</h3>
    <h3>Total Sales: ₱{total_sales:,}</h3>

    <a href="/admin/add" style="color:#ffb703;">+ Add New Product</a>

    <h3>Product Inventory</h3>
    <table>
        <tr>
            <th>Image</th>
            <th>Product</th>
            <th>Brand</th>
            <th>Category</th>
            <th>Price</th>
            <th>Stocks</th>
            <th>Rating</th>
            <th>Actions</th>
        </tr>
        {product_rows}
    </table>

    <h3>All Transactions</h3>
    <table>
        <tr>
            <th>Tracking</th>
            <th>Date</th>
            <th>Time</th>
            <th>Customer</th>
            <th>Product</th>
            <th>Qty</th>
            <th>Payment</th>
            <th>Status</th>
            <th>Amount</th>
        </tr>
        {order_rows}
    </table>
    """)

@app.route("/admin/add", methods=["GET", "POST"])
def admin_add():
    if session.get("role") != "admin":
        return redirect("/login")

    if request.method == "POST":
        new_id = max(p["id"] for p in products) + 1

        size_text = request.form["sizes"]
        size_dict = {}

        for item in size_text.split(","):
            size, stock = item.split(":")
            size_dict[size.strip()] = int(stock.strip())

        products.append({
            "id": new_id,
            "name": request.form["name"],
            "brand": request.form["brand"],
            "category": request.form["category"],
            "price": int(request.form["price"]),
            "image": request.form["image"],
            "sizes": size_dict,
            "description": request.form["description"],
            "trending": "trending" in request.form,
            "new_arrival": "new_arrival" in request.form,
            "rating": float(request.form["rating"]),
            "reviews": int(request.form["reviews"])
        })

        return redirect("/admin")

    return layout("""
    <div class="form-box">
        <h2>Add Product</h2>
        <form method="POST">
            <input name="name" placeholder="Product Name" required><br>
            <input name="brand" placeholder="Brand" required><br>
            <input name="category" placeholder="Category" required><br>
            <input name="price" type="number" placeholder="Price" required><br>
            <input name="image" placeholder="Online Image URL" required><br>
            <input name="sizes" placeholder="Example: 7:5, 8:4, 9:3" required><br>
            <input name="description" placeholder="Description" required><br>
            <input name="rating" type="number" step="0.1" value="4.5" required><br>
            <input name="reviews" type="number" value="0" required><br>
            <label><input type="checkbox" name="trending"> Trending 2026</label><br>
            <label><input type="checkbox" name="new_arrival"> New Arrival</label><br>
            <button>Add Product</button>
        </form>
    </div>
    """)

@app.route("/admin/edit/<int:product_id>", methods=["GET", "POST"])
def admin_edit(product_id):
    if session.get("role") != "admin":
        return redirect("/login")

    p = find_product(product_id)

    if not p:
        return redirect("/admin")

    if request.method == "POST":
        p["name"] = request.form["name"]
        p["brand"] = request.form["brand"]
        p["category"] = request.form["category"]
        p["price"] = int(request.form["price"])
        p["image"] = request.form["image"]
        p["description"] = request.form["description"]
        p["rating"] = float(request.form["rating"])
        p["reviews"] = int(request.form["reviews"])
        p["trending"] = "trending" in request.form
        p["new_arrival"] = "new_arrival" in request.form

        size_dict = {}
        for item in request.form["sizes"].split(","):
            size, stock = item.split(":")
            size_dict[size.strip()] = int(stock.strip())

        p["sizes"] = size_dict

        return redirect("/admin")

    current_sizes = ", ".join([f"{s}:{q}" for s, q in p["sizes"].items()])
    trending_checked = "checked" if p.get("trending") else ""
    new_checked = "checked" if p.get("new_arrival") else ""

    return layout(f"""
    <div class="form-box">
        <h2>Edit Product</h2>
        <form method="POST">
            <input name="name" value="{p['name']}" required><br>
            <input name="brand" value="{p['brand']}" required><br>
            <input name="category" value="{p['category']}" required><br>
            <input name="price" type="number" value="{p['price']}" required><br>
            <input name="image" value="{p['image']}" required><br>
            <input name="sizes" value="{current_sizes}" required><br>
            <input name="description" value="{p['description']}" required><br>
            <input name="rating" type="number" step="0.1" value="{p.get('rating', 4.5)}" required><br>
            <input name="reviews" type="number" value="{p.get('reviews', 0)}" required><br>
            <label><input type="checkbox" name="trending" {trending_checked}> Trending 2026</label><br>
            <label><input type="checkbox" name="new_arrival" {new_checked}> New Arrival</label><br>
            <button>Save Changes</button>
        </form>
    </div>
    """)

@app.route("/admin/delete/<int:product_id>")
def admin_delete(product_id):
    if session.get("role") != "admin":
        return redirect("/login")

    global products
    products = [p for p in products if p["id"] != product_id]
    return redirect("/admin")

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000)),
        debug=True
    )