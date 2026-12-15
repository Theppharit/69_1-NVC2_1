
from flask import Flask, render_template_string

app = Flask(__name__)

products = [
    {"name": "ถุงผ้ารักษ์โลก", "price": 59, "detail": "ลดการใช้ถุงพลาสติก"},
    {"name": "แก้วน้ำรักษ์โลก", "price": 89, "detail": "ใช้ซ้ำได้ทุกวัน"},
    {"name": "แปรงสีฟันไม้ไผ่", "price": 39, "detail": "เป็นมิตรต่อสิ่งแวดล้อม"},
    {"name": "หลอดสแตนเลส", "price": 49, "detail": "ลดขยะพลาสติก"}
]

@app.route("/")
def home():
    return render_template_string("""
    <!DOCTYPE html>
    <html lang="th">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <title>Green Life Shop</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                margin: 0;
                background: #f1f7ee;
                color: #304b32;
            }
            header {
                background: #356b45;
                color: white;
                text-align: center;
                padding: 35px;
            }
            nav {
                background: #dcebd7;
                text-align: center;
                padding: 15px;
            }
            nav a {
                color: #285b35;
                margin: 15px;
                text-decoration: none;
                font-weight: bold;
            }
            .banner {
                text-align: center;
                padding: 35px;
            }
            .products {
                display: flex;
                flex-wrap: wrap;
                justify-content: center;
                gap: 20px;
                padding: 20px;
            }
            .card {
                background: white;
                width: 210px;
                padding: 20px;
                text-align: center;
                border-radius: 15px;
                box-shadow: 0 3px 10px #cccccc;
            }
            .emoji {
                font-size: 55px;
            }
            button {
                background: #356b45;
                color: white;
                border: none;
                padding: 10px 20px;
                border-radius: 8px;
                cursor: pointer;
            }
            footer {
                background: #356b45;
                color: white;
                text-align: center;
                padding: 20px;
                margin-top: 30px;
            }
        </style>
    </head>
    <body>
        <header>
            <h1>🌿 GREEN LIFE SHOP</h1>
            <p>ร้านค้ารักษ์โลก เพื่อสิ่งแวดล้อมที่ยั่งยืน</p>
        </header>

        <nav>
            <a href="/">หน้าแรก</a>
            <a href="#products">สินค้า</a>
            <a href="#about">เกี่ยวกับเรา</a>
            <a href="#contact">ติดต่อเรา</a>
        </nav>

        <section class="banner">
            <h2>เลือกใช้สินค้า ร่วมรักษ์โลก 🌎</h2>
            <p>ลดพลาสติก เพิ่มการใช้ซ้ำ เพื่อโลกที่ดีขึ้น</p>
        </section>

        <h2 style="text-align:center" id="products">🛍️ สินค้าของเรา</h2>

        <section class="products">
            {% for product in products %}
            <div class="card">
                <div class="emoji">🌱</div>
                <h3>{{ product.name }}</h3>
                <p>{{ product.detail }}</p>
                <h3>{{ product.price }} บาท</h3>
                <button onclick="alert('ขอบคุณที่สนใจสินค้า Green Life Shop')">
                    สนใจสินค้า
                </button>
            </div>
            {% endfor %}
        </section>

        <section class="banner" id="about">
            <h2>เกี่ยวกับร้าน Green Life Shop</h2>
            <p>เราจำหน่ายสินค้าที่เป็นมิตรต่อสิ่งแวดล้อม
            เพื่อช่วยลดขยะและลดการใช้พลาสติก</p>
        </section>

        <footer id="contact">
            <h3>ติดต่อ Green Life Shop</h3>
            <p>ขอบคุณที่ร่วมเป็นส่วนหนึ่งในการรักษ์โลก 🌳</p>
        </footer>
    </body>
    </html>
    """, products=products)

if __name__ == "__main__":
    app.run(debug=True)
