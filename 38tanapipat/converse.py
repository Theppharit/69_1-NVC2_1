
from flask import Flask, render_template_string

app = Flask(__name__)

products = [
    {"name": "Nike Air Max", "price": 2500, "image": "https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=500"},
    {"name": "Adidas Running", "price": 1800, "image": "https://images.unsplash.com/photo-1608231387042-66d1773070a5?w=500"},
    {"name": "รองเท้าผ้าใบ", "price": 990, "image": "https://images.unsplash.com/photo-1525966222134-fcfa99b8ae77?w=500"},
    {"name": "รองเท้ากีฬา", "price": 1500, "image": "https://images.unsplash.com/photo-1460353581641-37baddab0fa2?w=500"}
]

html = """
<!DOCTYPE html>
<html lang="th">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>TORO SHOES</title>

    <style>
        * {
            box-sizing: border-box;
        }

        body {
            margin: 0;
            font-family: Arial, sans-serif;
            background-color: #f2f4f7;
        }

        header {
            background-color: #172554;
            color: white;
            text-align: center;
            padding: 25px;
        }

        nav {
            background-color: #1e3a8a;
            padding: 15px;
            text-align: center;
        }

        nav a {
            color: white;
            text-decoration: none;
            margin: 15px;
            font-weight: bold;
        }

        .banner {
            background-color: #dbeafe;
            text-align: center;
            padding: 45px 15px;
        }

        .banner h2 {
            color: #172554;
        }

        .products {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
            gap: 20px;
            padding: 25px;
            max-width: 1100px;
            margin: auto;
        }

        .card {
            background-color: white;
            border-radius: 12px;
            padding: 15px;
            text-align: center;
            box-shadow: 0 2px 8px #cccccc;
        }

        .card img {
            width: 100%;
            height: 180px;
            object-fit: cover;
            border-radius: 8px;
        }

        .price {
            color: #dc2626;
            font-size: 20px;
            font-weight: bold;
        }

        .button {
            background-color: #1e40af;
            color: white;
            border: none;
            padding: 10px 20px;
            border-radius: 6px;
            cursor: pointer;
        }

        footer {
            background-color: #172554;
            color: white;
            text-align: center;
            padding: 20px;
        }
    </style>
</head>

<body>

    <header>
        <h1>TORO SHOES</h1>
        <p>ร้านขายรองเท้า รองเท้าสวย ใส่สบาย</p>
    </header>

    <nav>
        <a href="#home">หน้าแรก</a>
        <a href="#products">สินค้า</a>
        <a href="#about">เกี่ยวกับเรา</a>
    </nav>

    <section class="banner" id="home">
        <h2>ยินดีต้อนรับสู่ TORO SHOES</h2>
        <p>เลือกรองเท้าที่ใช่ ในราคาที่คุณชอบ</p>
    </section>

    <h2 style="text-align:center;" id="products">
        สินค้าของเรา
    </h2>

    <div class="products">
        {% for product in products %}
        <div class="card">
            <img src="{{ product.image }}" alt="{{ product.name }}">
            <h3>{{ product.name }}</h3>
            <p class="price">{{ "{:,}".format(product.price) }} บาท</p>
            <button class="button"
                onclick="alert('คุณเลือก {{ product.name }} แล้ว')">
                เลือกสินค้า
            </button>
        </div>
        {% endfor %}
    </div>

    <section class="banner" id="about">
        <h2>เกี่ยวกับร้าน TORO SHOES</h2>
        <p>ร้านจำหน่ายรองเท้าหลากหลายรูปแบบ
        สำหรับทุกคน</p>
    </section>

    <footer>
        <p>TORO SHOES</p>
        <p>ขอบคุณที่เข้าชมเว็บไซต์ของเรา</p>
    </footer>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(html, products=products)


if __name__ == "__main__":
    app.run(debug=True)
